import time
import functools
from utils.colors import yellow, dim, red


def timer(func):
    """ديكوريتور يقيس وقت تنفيذ الدالة ويطبعه."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start  = time.perf_counter()
        result = func(*args, **kwargs)
        end    = time.perf_counter()
        print(dim(f"  ⏱  {func.__name__} أخذ {end - start:.3f}s"))
        return result
    return wrapper


def retry(times=2):
    """
    ديكوريتور يعيد تشغيل الدالة إذا فشلت.
    استخدمته مع قراءة الملفات لأن Tesseract أحياناً يفشل في المحاولة الأولى
    فأردت إعطاءه فرصة ثانية بدل ما يتوقف البرنامج.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    if attempt < times:
                        print(yellow(f"  ⚠  محاولة {attempt} فشلت، أعيد المحاولة..."))
            raise last_error
        return wrapper
    return decorator


def require_login(func):
    """
    ديكوريتور يتحقق إن المستخدم مسجّل دخول قبل تشغيل الدالة.
    إذا ما في مستخدم يطبع رسالة خطأ ويوقف التنفيذ.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        user = args[0] if args else None
        if user is None or not getattr(user, "username", None):
            print(red("  ✘  يجب تسجيل الدخول أولاً."))
            return None
        return func(*args, **kwargs)
    return wrapper


def log_action(func):
    """
    ديكوريتور يسجّل كل عملية في ملف activity.log
    عشان نعرف مين سوى إيش ومتى في حال راجعنا السجل لاحقاً.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        import os
        from datetime import datetime

        log_dir  = os.path.join(os.path.dirname(__file__), "..", "user_data")
        log_file = os.path.join(log_dir, "activity.log")
        os.makedirs(log_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            user_tag = args[0].username
        except (IndexError, AttributeError):
            user_tag = "unknown"

        status = "SUCCESS"
        result = None
        try:
            result = func(*args, **kwargs)
        except Exception as e:
            status = f"ERROR: {e}"
            raise
        finally:
            try:
                with open(log_file, "a", encoding="utf-8") as f:
                    f.write(f"[{timestamp}] [{user_tag}] {func.__name__} → {status}\n")
            except OSError:
                pass

        return result
    return wrapper