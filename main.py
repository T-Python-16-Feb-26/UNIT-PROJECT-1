from colorama import *
init(autoreset=True)

from quran.surah import Quran
from users.student import Student
from users.admin import Admin
from progress.tracker import ProgressTracker
from progress.recommender import Recommender


def main():

    quran = Quran()

    while True:

        print(Fore.CYAN + "\nQuran Memorizer")

        print("1. Student")
        print("2. Teacher")
        print(Fore.RED + "3. Exit")

        user = input("Select user: ")

        if user == "1":

            username = input("Username: ")
            password = input("Password: ")

            student = Student(username, password)

            tracker = ProgressTracker(student, quran)
            recommender = Recommender(student, quran)

            while True:

                print("\nStudent Menu")

                print("1. Surah List")
                print("2. View Surah")
                print("3. Mark Memorized")
                print("4. View Progress")
                print("5. View Review")
                print(Fore.RED + "6. Log out")

                choice = input("Option: ")

                if choice == "1":
                    quran.list_surahs()

                elif choice == "2":
                    quran.list_surahs()
                    s = input("Surah number: ")
                    quran.show_surah(s)

                elif choice == "3":
                    quran.list_surahs()
                    
                    s = input("Surah number: ")
                    start = int(input("From ayah: "))
                    end = int(input("To ayah: "))
                    student.mark_verse(s, start, end)
                    

                elif choice == "4":
                    tracker.show_progress()

                elif choice == "5":
                    recommender.recommend()

                elif choice == "6":
                    break

        elif user == "2":

            username = input("Username: ")
            password = input("Password: ")

            try:
                admin = Admin(username, password)
            except ValueError as e:
                print(e)
                continue

            while True:

                print("\nTeacher Menu")

                print("1. Student List")
                print("2. Assign Review")
                print(Fore.RED + "3. Log out")

                choice = input("Option: ")

                if choice == "1":
                    admin.list_students()

                elif choice == "2":

                    student = input("Student name: ")

                    quran.list_surahs()

                    s = input("Surah number: ")
                    start = int(input("From ayah: "))
                    end = int(input("To ayah: "))

                    admin.recommend_for_student(student, s, start, end)

                elif choice == "3":
                    break

        elif user == "3":

            print(Fore.LIGHTYELLOW_EX + "Goodbye!")
            break


if __name__ == "__main__":
    main()