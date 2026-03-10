import hashlib
import json
import os
from data.health_ranges import get_age_category, VALID_GENDERS

# Path to local storage for user profiles
DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "user_data")

def secure_password(password):
    """
    Hashes a password using SHA-256.
    Added .strip() to handle accidental white spaces.
    """
    clean_password = password.strip()
    return hashlib.sha256(clean_password.encode()).hexdigest()

class User:
    max_attempts = 3

    def __init__(self, name, age, gender, username, password_hash="", report_ids=None):
        self.name = name
        self.age = age
        self.gender = gender
        self.username = username.strip().lower() # Normalize username
        self.password_hash = password_hash
        self.report_ids = report_ids if report_ids is not None else []

    @property
    def age_group(self):
        return get_age_category(self.age)

    @property
    def num_reports(self):
        return len(self.report_ids)

    @staticmethod
    def _ensure_dir():
        if not os.path.exists(DATA_PATH):
            os.makedirs(DATA_PATH)

    @classmethod
    def load_database(cls):
        """قراءة قاعدة البيانات مع حماية ضد الملفات الفارغة"""
        cls._ensure_dir()
        file_path = os.path.join(DATA_PATH, "users.json")

        # إذا الملف مو موجود أصلاً
        if not os.path.exists(file_path):
            return {}

        # إذا الملف موجود بس فاضي
        if os.path.getsize(file_path) == 0:
            return {}

        try:
            with open(file_path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return {}

    def save_current_user(self):
        """Saves or updates the user profile in local storage."""
        data = self.load_database()
        data[self.username] = {
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "username": self.username,
            "password_hash": self.password_hash,
            "report_ids": self.report_ids,
        }
        file_path = os.path.join(DATA_PATH, "users.json")
        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)

    @classmethod
    def login(cls, username, password):
        """Validates credentials and returns a User instance."""
        db = cls.load_database()
        # Ensure we check the lowercase version of the username
        user_data = db.get(username.strip().lower())

        if not user_data:
            raise ValueError("User not found!")

        # Compare hashed inputs
        if user_data['password_hash'] != secure_password(password):
            raise ValueError("Incorrect password!")

        return cls(**user_data)

    @classmethod
    def register(cls, name, age, gender, username, password):
        """Creates a new user account if the username is unique."""
        db = cls.load_database()
        clean_username = username.strip().lower()

        if clean_username in db:
            raise ValueError("Username already exists!")

        new_user = cls(name, age, gender, clean_username, secure_password(password))
        new_user.save_current_user()
        return new_user

    def add_report(self, report_id):
        if report_id not in self.report_ids:
            self.report_ids.append(report_id)
            self.save_current_user()

    def delete_report(self, report_id):
        """
        تحذف تقرير من قائمة المستخدم وتمسحه من القرص كذلك.
        ترجع True إذا نجحت وFalse إذا ما لقت التقرير.
        """
        if report_id not in self.report_ids:
            return False

        self.report_ids.remove(report_id)
        self.save_current_user()

        # نحاول نحذف الملف من القرص - إذا فشل ما نوقف البرنامج
        from models.report import REPORTS_DIR
        report_path = os.path.join(REPORTS_DIR, f"{report_id}.json")
        try:
            if os.path.isfile(report_path):
                os.remove(report_path)
        except OSError:
            pass

        return True

    def change_password(self, old_password, new_password):
        """
        تغيّر كلمة المرور بعد التحقق من الكلمة القديمة.
        استخدمت نفس دالة secure_password عشان الـ hashing يكون متسق.
        """
        if secure_password(old_password) != self.password_hash:
            raise ValueError("Current password is incorrect.")
        if len(new_password.strip()) < 4:
            raise ValueError("New password must be at least 4 characters.")

        self.password_hash = secure_password(new_password)
        self.save_current_user()