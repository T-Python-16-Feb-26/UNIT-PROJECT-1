import json
import os
import uuid
import hashlib
from datetime import datetime

BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(BASE_DIR, "user_data", "reports")
DATE_FORMAT = "%Y-%m-%d"


class Report:
    def __init__(self, report_id, username, date, filename, values):
        self.report_id = report_id
        self.username  = username.lower()
        self.date      = date
        self.filename  = filename
        self.values    = values

    @classmethod
    def create_new(cls, username, filename, values):
        """تنشئ تقرير جديد بـ ID عشوائي وتاريخ اليوم."""
        rid  = uuid.uuid4().hex[:8].upper()
        date = datetime.now().strftime(DATE_FORMAT)
        return cls(rid, username.lower(), date, filename, values)

    def save_to_file(self):
        """تحفظ بيانات التقرير كملف JSON."""
        if not os.path.exists(REPORTS_DIR):
            os.makedirs(REPORTS_DIR)

        path = os.path.join(REPORTS_DIR, f"{self.report_id}.json")
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self.__dict__, f, indent=4, ensure_ascii=False)
        except OSError as e:
            raise OSError(f"Failed to save report: {e}")

    @classmethod
    def load(cls, report_id):
        """تحمّل تقرير محدد من الـ JSON باستخدام الـ ID."""
        path = os.path.join(REPORTS_DIR, f"{report_id}.json")

        if not os.path.isfile(path):
            raise FileNotFoundError(f"Report {report_id} not found.")

        try:
            with open(path, "r", encoding="utf-8") as f:
                d = json.load(f)
                fname = d.get("filename") or d.get("source_file")
                return cls(d["report_id"], d["username"], d["date"], fname, d["values"])
        except (json.JSONDecodeError, KeyError):
            raise ValueError(f"Report file {report_id} is corrupted.")

    @classmethod
    def load_user_history(cls, username):
        """
        تجيب كل تقارير المستخدم المحفوظة وترتبها حسب التاريخ
        من الأقدم للأحدث عشان reports[-1] يكون دائماً آخر تقرير.
        """
        reports = []
        if not os.path.exists(REPORTS_DIR):
            return reports

        for fname in os.listdir(REPORTS_DIR):
            if not fname.endswith(".json"):
                continue
            try:
                r = cls.load(fname[:-5])
                if r.username == username.lower():
                    reports.append(r)
            except (FileNotFoundError, ValueError):
                continue

        # نرتب حسب التاريخ عشان الأحدث يكون في النهاية
       
        reports.sort(key=lambda r: r.date)
        return reports

    @classmethod
    def check_duplicate(cls, username, new_values):
        """
        نتحقق إذا المستخدم رفع نفس التقرير اليوم أو لا.
        الطريقة: نحول القيم لنص ثم نسوي له بصمة إلكترونية (Hash)
        ونقارنها مع التقارير المحفوظة لنفس اليوم.
        """
        today    = datetime.now().strftime(DATE_FORMAT)
        existing = cls.load_user_history(username)

        # نحول القيم الجديدة لنص ونسوي له hash
        new_text = ""
        for k in sorted(new_values.keys()):
            new_text += k + str(new_values[k])
        new_hash = hashlib.md5(new_text.encode()).hexdigest()[:12]

        for r in existing:
            if r.date == today:
                # نسوي نفس الشيء للتقرير المحفوظ
                old_text = ""
                for k in sorted(r.values.keys()):
                    old_text += k + str(r.values[k])
                old_hash = hashlib.md5(old_text.encode()).hexdigest()[:12]

                if old_hash == new_hash:
                    return True

        return False