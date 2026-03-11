
# ربطت هنا كل الأجزاء مع بعض وعملت حلقة التفاعل مع المستخدم

import os
import sys
import getpass

if os.name == 'nt':
    try:
        import colorama
        colorama.init(autoreset=True)
    except ImportError:
        pass

from models.user              import User
from models.report            import Report
from modules.report_reader    import get_content_from_file
from modules.health_analyzer  import run_analysis
from modules.alerts           import generate_health_alerts
from modules.history_manager  import fetch_user_history, display_history_summary, analyze_recent_trends
from utils.parser             import extract_tests_from_text
from utils.colors             import banner, section, line, success_msg, error_msg, warning_msg, info_msg, bold, cyan, yellow, dim, status_badge
from utils.interface          import get_dynamic_greeting, typewriter_effect, draw_colored_scale
from utils.validators         import check_name, check_age, check_gender, check_username, check_password, check_new_password, check_report_index
from utils.file_handler       import validate_file_path, copy_to_storage, select_file_via_gui
from utils.decorators         import log_action, require_login




def prompt_validated(prompt_text, validator_fn, *args):
    """
    يطلب إدخال من المستخدم ويعيد المحاولة تلقائياً لو كان الإدخال خاطئ.
    استخدمت while True عشان ما يتقدم إلا لو القيمة صحيحة.
    """
    while True:
        try:
            raw = input(f"  {prompt_text}: ").strip()
            return validator_fn(raw, *args)
        except ValueError as e:
            print(error_msg(str(e)))
        except KeyboardInterrupt:
            print()
            print(info_msg("Cancelled."))
            return None


def show_menu(options: dict):
    while True:
        for key, label in options.items():
            print(f"  {cyan(f'[{key}]')}  {label}")
        try:
            choice = input(f"\n  {bold('Select option')}: ").strip()
        except KeyboardInterrupt:
            print()
            return "0"
        if choice in options:
            return choice
        print(error_msg(f"Invalid choice. Please pick from: {', '.join(options.keys())}"))
        print()



#  سيناريو 1: تسجيل حساب جديد


def flow_register():
    print(banner("Create New Account"))

    name     = prompt_validated("Full name",                         check_name)
    age      = prompt_validated("Age",                               check_age)
    gender   = prompt_validated("Gender (male/female)",              check_gender)
    username = prompt_validated("Username (letters & numbers only)", check_username)

    if None in (name, age, gender, username):
        print(info_msg("Registration cancelled."))
        return None

    # كلمة المرور ما تظهر على الشاشة أثناء الكتابة
    while True:
        try:
            pw = getpass.getpass("  Password (min 4 chars): ")
            check_password(pw)
            break
        except ValueError as e:
            print(error_msg(str(e)))
        except KeyboardInterrupt:
            print()
            print(info_msg("Registration cancelled."))
            return None

    try:
        user = User.register(name, age, gender, username, pw)
        print()
        print(success_msg(f"Account created successfully! Welcome, {user.name}."))
        return user
    except ValueError as e:
        print(error_msg(str(e)))
        return None



#  سيناريو 2: تسجيل الدخول مع عد المحاولات


def flow_login():
    print(banner("Login"))

    attempts = 0
    max_att  = User.max_attempts

    while attempts < max_att:
        remaining = max_att - attempts
        if attempts > 0:
            print(warning_msg(f"Attempts remaining: {remaining}"))

        try:
            username = input("  Username: ").strip().lower()
            password = getpass.getpass("  Password: ")
        except KeyboardInterrupt:
            print()
            print(info_msg("Login cancelled."))
            return None

        try:
            user = User.login(username, password)
            print()
            typewriter_effect(get_dynamic_greeting(user.name))
            print(info_msg(f"You have {user.num_reports} saved report(s)."))
            return user
        except ValueError as e:
            print(error_msg(str(e)))
            attempts += 1

    print(error_msg("Too many failed attempts. Returning to main menu."))
    return None



#  سيناريو 3: رفع وتحليل تقرير


@log_action
def flow_upload_report(user: User):
    print(banner("Upload & Analyze Report"))

    print(info_msg("Opening file picker..."))
    filepath = select_file_via_gui()

    if not filepath:
        try:
            filepath = input("  File path (manual): ").strip()
        except KeyboardInterrupt:
            print()
            print(info_msg("Cancelled."))
            return

    if not filepath:
        print(warning_msg("No file selected. Returning to menu."))
        return

    try:
        filepath = validate_file_path(filepath)
    except (FileNotFoundError, ValueError) as e:
        print(error_msg(str(e)))
        return

    print(info_msg("Reading file..."))
    try:
        raw_text = get_content_from_file(filepath)
    except Exception as e:
        print(error_msg(str(e)))
        return

    print(info_msg("Analyzing values..."))
    values = extract_tests_from_text(raw_text)

    if not values:
        print(error_msg("No test values found. Please check the file quality."))
        return

    if Report.check_duplicate(user.username, values):
        print(warning_msg("This report was already uploaded today. Skipping."))
        return

    results = run_analysis(values, user.gender, user.age_group)
    alerts  = generate_health_alerts(results)

    report = Report.create_new(user.username, os.path.basename(filepath), values)
    report.save_to_file()
    user.add_report(report.report_id)
    copy_to_storage(filepath)

    print(section(f"Results  —  ID: {report.report_id}"))

    for r in results:
        badge   = status_badge(r.status.upper())
        val_str = f"{r.value}  {dim(r.unit)}"
        print(f"\n  {bold(r.display_name):<30} {badge}  {val_str}")

        if (r.normal_low  is not None and
            r.normal_high is not None and
            r.normal_high < 500        and
            not r.is_suspicious):
            print(draw_colored_scale(r.value, r.normal_low, r.normal_high))

    if alerts:
        print(section("Health Alerts"))
        for alert in alerts:
            print(alert)
    else:
        print(f"\n{success_msg('All values are within normal range.')}")

    print(f"\n{success_msg(f'Report saved — ID: {report.report_id}')}")



#  سيناريو 4: عرض التاريخ


@require_login
def flow_view_history(user: User):
    print(banner("Report History"))
    reports = fetch_user_history(user.username)
    print(display_history_summary(reports))



#  سيناريو 5: تحليل التغيرات بين تقريرين

@require_login
def flow_trends(user: User):
    print(banner("Trend Analysis"))
    print(analyze_recent_trends(user.username))



#  سيناريو 6: حذف تقرير


@require_login
def flow_delete_report(user: User):
    print(banner("Delete a Report"))

    reports = fetch_user_history(user.username)

    if not reports:
        print(warning_msg("No reports to delete."))
        return

    print()
    for idx, r in enumerate(reports, start=1):
        print(f"  {cyan(f'[{idx}]')}  {r.date}  —  ID: {r.report_id}  ({len(r.values)} tests)")
    print(f"  {cyan('[0]')}  Cancel")
    print()

    while True:
        try:
            raw = input("  Select report to delete: ").strip()
        except KeyboardInterrupt:
            print()
            print(info_msg("Cancelled."))
            return
        if raw == "0":
            print(info_msg("Cancelled."))
            return
        try:
            idx = check_report_index(raw, len(reports))
            break
        except ValueError as e:
            print(error_msg(str(e)))

    target = reports[idx]

    try:
        confirm = input(f"  {yellow(f'Delete report {target.report_id}? (yes/no): ')}").strip().lower()
    except KeyboardInterrupt:
        print()
        print(info_msg("Deletion cancelled."))
        return

    if confirm not in ("yes", "y"):
        print(info_msg("Deletion cancelled."))
        return

    if user.delete_report(target.report_id):
        print(success_msg(f"Report {target.report_id} deleted."))
    else:
        print(error_msg("Could not delete report."))



#  سيناريو 7: تغيير كلمة المرور


@require_login
def flow_change_password(user: User):
    print(banner("Change Password"))

    while True:
        try:
            old_pw  = getpass.getpass("  Current password: ")
            new_pw  = getpass.getpass("  New password: ")
            conf_pw = getpass.getpass("  Confirm new password: ")
            check_new_password(new_pw, conf_pw)
            user.change_password(old_pw, new_pw)
            print(success_msg("Password changed successfully."))
            return

        except KeyboardInterrupt:
            print()
            print(info_msg("Cancelled."))
            return

        except ValueError as e:
            print(error_msg(str(e)))
            try:
                retry = input("  Try again? (yes/no): ").strip().lower()
            except KeyboardInterrupt:
                print()
                print(info_msg("Cancelled."))
                return
            if retry not in ("yes", "y"):
                return


#  سيناريو 8: الإرشادات


def flow_help():
    print(banner("Help & Guidelines"))

    print(section("How to Use"))
    print(info_msg("1. Register a new account or login with your credentials."))
    print(info_msg("2. Upload a blood test report (PDF or image file)."))
    print(info_msg("3. The system extracts and analyzes your values automatically."))
    print(info_msg("4. View colored results with a visual scale indicator."))
    print(info_msg("5. Use Trend Analysis to compare your last two reports."))
    print(info_msg("6. Delete old reports from the Delete a Report menu."))

    print(section("Result Status Guide"))
    print(f"  {status_badge('NORMAL')}      Value is within the healthy range.")
    print(f"  {status_badge('ELEVATED')}    Slightly above normal — monitor it.")
    print(f"  {status_badge('HIGH')}        Significantly above normal.")
    print(f"  {status_badge('LOW')}         Below the normal range.")

    print(section("The Scale Indicator"))
    print(f"  {yellow('Yellow')} zone   ->  Below normal range")
    print(info_msg("Green  zone   ->  Normal (healthy) range"))
    print(info_msg("Red    zone   ->  Above normal range"))
    print(f"  {bold('^')} marker      ->  Your current value position on the scale")

    print(section("Supported File Types"))
    print(info_msg("PDF  |  JPG  |  JPEG  |  PNG"))

    print(section("Tips for Best Results"))
    print(info_msg("- Make sure the report image is clear and not blurry."))
    print(info_msg("- High-resolution scans give more accurate readings."))
    print(info_msg("- Upload reports in order (oldest first) for correct trends."))

    print(section("Disclaimer"))
    print(f"  {yellow('!  This app is for personal tracking only.')}")
    print(f"  {yellow('!  It is NOT a substitute for medical advice.')}")
    print(f"  {yellow('!  Always consult a licensed physician.')}")



def menu_main():
    """القائمة قبل تسجيل الدخول."""
    return show_menu({
        "1": "Login",
        "2": "Register",
        "0": "Exit",
    })


def menu_user(user: User):
    """القائمة بعد تسجيل الدخول."""
    print(f"\n{line()}")
    print(info_msg(f"Logged in as: {bold(user.name)}  |  Reports: {user.num_reports}"))
    return show_menu({
        "1": "Upload & Analyze Report",
        "2": "View Report History",
        "3": "Analyze Trends",
        "4": "Delete a Report",
        "5": "Change Password",
        "6": "Help & Guidelines",
        "0": "Logout",
    })



def main():
    print(banner("HealthScan  —  Blood Test Analyzer"))
    print(dim("  For personal tracking only. Not a substitute for medical advice.\n"))

    current_user = None

    while True:
        try:
            if current_user is None:
                choice = menu_main()

                if choice == "0":
                    print(info_msg("Goodbye! 💙"))
                    sys.exit(0)
                elif choice == "1":
                    current_user = flow_login()
                elif choice == "2":
                    current_user = flow_register()

            else:
                while current_user is not None:
                    choice = menu_user(current_user)

                    if choice == "0":
                        print(info_msg(f"Logged out. See you, {current_user.name}!"))
                        current_user = None
                        break
                    elif choice == "1":
                        flow_upload_report(current_user)
                    elif choice == "2":
                        flow_view_history(current_user)
                    elif choice == "3":
                        flow_trends(current_user)
                    elif choice == "4":
                        flow_delete_report(current_user)
                    elif choice == "5":
                        flow_change_password(current_user)
                    elif choice == "6":
                        flow_help()

                    try:
                        input(f"\n  {dim('Press Enter to continue...')}")
                    except KeyboardInterrupt:
                        print()

        except KeyboardInterrupt:
            print()
            print(warning_msg("Operation cancelled. Returning to menu..."))
            print()


if __name__ == "__main__":
    main()