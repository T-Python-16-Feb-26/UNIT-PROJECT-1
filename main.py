from core.auth import login
from core.challenges import show_challenge
from core.reports import generate_report
from core.leaderboard import show_leaderboard
from core.dashboard import show_dashboard
from core.admin import manage_students
from core.weekly_challenges import weekly_challenges_menu



def main():
    try:
        print("===== Tuwaiq Smart Path Login =====")
        username, role = login()

        if username is None:
            print("Authentication failed! Exiting...")
            return

        print(f"\nWelcome {username}! Role: {role}\n")

        while True:
            print("===== Main Menu =====")

            if role == "user":
                print("1. Weekly Challenge")
                print("2. Generate Report")
                print("3. Leaderboard")
                print("4. Dashboard")
                print("5. Exit")
                choice = input("Choose option: ").strip()

                if choice == "1":
                     weekly_challenges_menu(username)
                elif choice == "2":
                    generate_report(username)
                elif choice == "3":
                    show_leaderboard(role)
                elif choice == "4":
                    show_dashboard(username)     
                elif choice == "5":
                    print("Goodbye!")
                    break
                else:
                    print("Invalid option, please choose again.\n")

            elif role == "admin":
                print("1. View Leaderboard")
                print("2. Manage Students")
                print("3. Exit")
                choice = input("Choose option: ").strip()

                if choice == "1":
                    show_leaderboard(role)
                elif choice == "2":
                    manage_students()
                elif choice == "3":
                    print("Goodbye Admin!")
                    break
                else:
                    print("Invalid option, please choose again.\n")

            else:
                print("Unknown role! Exiting...")
                break

    except FileNotFoundError as e:
        print(f"Error: {e} - تأكد من وجود الملفات المطلوبة")
    except KeyError as e:
        print(f"Error: {e} - تحقق من بيانات الطلاب في JSON")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__== "__main__":
    main()