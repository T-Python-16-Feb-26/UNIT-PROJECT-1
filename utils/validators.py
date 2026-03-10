from data.health_ranges import VALID_GENDERS

def check_age(value):
    value = str(value).strip()
    if not value:
        raise ValueError("Age cannot be empty.")
    if "." in value:
        raise ValueError("Age must be a whole number, not a decimal.")
    try:
        age = int(value)
    except ValueError:
        raise ValueError("Oops! Age needs to be a number.")
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age > 120:
        raise ValueError("Please provide a realistic age (0-120).")
    return age

def check_gender(value):
    clean_val = str(value).strip().lower()
    if not clean_val:
        raise ValueError("Gender cannot be empty.")
    mapping = {
        "m": "male", "male": "male", "1": "male", "man": "male",
        "f": "female", "female": "female", "2": "female", "woman": "female",
    }
    result = mapping.get(clean_val)
    if not result:
        raise ValueError("Please select 'male' or 'female' (or use m/f).")
    return result

def check_name(value):
    """تنظيف الاسم من المسافات الزائدة وتوحيد الأحرف"""
    # "  sArAh  aHMED " -> "Sarah Ahmed"
    value = " ".join(value.split())
    if not value:
        raise ValueError("Name cannot be empty.")
    if len(value) < 2:
        raise ValueError("Name is too short.")
    return value.title()

def check_username(value):
    value = value.strip()
    if not value:
        raise ValueError("Username cannot be empty.")
    if len(value) < 3:
        raise ValueError("Username must be at least 3 characters.")
    if not value.isalnum():
        raise ValueError("Username must be letters and numbers only.")
    return value.lower()

def check_password(value):
    if len(value) < 4:
        raise ValueError("Password must be at least 4 characters.")
    return value

def check_new_password(new_password, confirm_password):
    """
    نتحقق من كلمة المرور الجديدة عند تغييرها.
    شرطين: الطول الأدنى 4 أحرف، والكلمتين متطابقتين.
    """
    new_password     = new_password.strip()
    confirm_password = confirm_password.strip()
    if len(new_password) < 4:
        raise ValueError("New password must be at least 4 characters.")
    if new_password != confirm_password:
        raise ValueError("Passwords do not match. Please try again.")
    return new_password

def check_report_index(value, max_index):
    """
    نتحقق من رقم التقرير اللي يختاره المستخدم من القائمة.
    max_index هو عدد التقارير المتاحة - نرجع zero-based index.
    """
    value = str(value).strip()
    try:
        index = int(value)
    except ValueError:
        raise ValueError("Please enter a valid number.")
    if index < 1 or index > max_index:
        raise ValueError(f"Please choose a number between 1 and {max_index}.")
    return index - 1