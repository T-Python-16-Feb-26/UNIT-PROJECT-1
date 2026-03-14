import json
from colorama import Fore
from authentication import login , register
from session_manager import start_session
from report_system import show_report
from mood_session import mood_drawing_session
from dotenv import load_dotenv
import os

load_dotenv()
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


USER_FILE = "users.json"

def load_users():

    try:
        with open(USER_FILE, "r") as f:
            return json.load(f)
    except:
        return {"users": []}

def save_users(data):
    with open(USER_FILE, "w") as f:
        json.dump(data, f, indent=4)

def save_user_mood(username, mood):
    with open (USER_FILE, "r") as f:
        data = json.load(f)
    for user in data["users"]:
        if user["username"] == username:
            if "mood" not in user:
                user["mood"].append(mood)
    with open(USER_FILE, "w")as f:
        json.dump(data,f,indent = 4)

def start_session_menu(username):
    while True:
        print(Fore.LIGHTGREEN_EX+"\n--- Start Drawing Session --- ")
        print(Fore.WHITE+"1. Drawing with generated idea")
        print("2. Drwaing based on today's mood")
        print("3. Back to user menu")
        choice = input("choose: ")

        if choice == "1":
            start_session(username)
            
        elif choice == "2":
           mood_drawing_session(username)

        elif choice == "3":
            break
        else: 
            print(Fore.LIGHTRED_EX+ "Invalid choice. Try again")

##################################################################

def admin_menu(): #admin menu
    while True:

        print(Fore.LIGHTYELLOW_EX+"\n----------------- ArtMind CLI ADMIN -----------------")
        print(Fore.WHITE+"1. View Users Report")
        print("2. Delete User")
        print("3. Delete User Sessions")
        print("4. Best User(Most Sessions)")
        print("5. Exit to Main Menu")

        choice = input("Choose: ")

        data = load_users()

        # الجدول
        if choice == "1":
            print(Fore.LIGHTYELLOW_EX+"\n------------------------------------- Users Report --------------------------------------")
            print(Fore.LIGHTYELLOW_EX+f"{'Username':<20}{'Level':<20}{'points':<20}{'Membership':<20}{'Sessions:':<20}")
            print(Fore.LIGHTYELLOW_EX+"-"*89)

            for user in data["users"]:
                username = user["username"]
                level = user.get("level", "beginner")
                points = user.get("points", 0)
                membership = user.get("membership", "beginner")
                sessions = len(user.get("sessions", []))
               

                print (Fore.WHITE+f"{username:<18}{level:<23}{points:<23}{membership:<20}{sessions:<23}")

        #   حذف مستخدم
        elif choice == "2":
            username = input(Fore.WHITE+"Enter username to delete: ")

            for user in data["users"]:
                if user["username"] == username:
                    data["users"].remove(user)
                    save_users(data)
                    print(Fore.LIGHTRED_EX+"User deleted successfully.")
                    break
            else:
                print(Fore.LIGHTRED_EX+"User not found.")

        # حذف جلسات مستخدم
        elif choice == "3":
            username = input(Fore.WHITE+"Enter username: ")

            for user in data["users"]:
                if user["username"] == username:
                    user["sessions"] = []
                    save_users(data)
                    print("All sessions deleted.")
                    break
            else:
                print(Fore.CYAN+"User not found.")
        #افضل مستخدم
        elif choice == "4":
            best_user = None
            max_sessions = 0

            for user in data["users"]:
                sessions_count = len(user["sessions"])

                if sessions_count > max_sessions:
                    max_sessions = sessions_count
                    best_user = user["username"]

            if best_user:
                print(Fore.WHITE+" Best User:")
                print(best_user, "with", max_sessions, "sessions")
            else:
                print(Fore.CYAN+"No sessions found.")   
        #خروج
        elif choice == "5":
            print(Fore.LIGHTBLUE_EX+"Exiting Admin Menu...")
            break

        else:
            print(Fore.LIGHTRED_EX+ "Invalid choice.")
            
       
################################################################
def main_menu():  #main menu
    while True:
        print (Fore.LIGHTMAGENTA_EX+"\n------------------ ArtMind CLI ------------------")
        print (Fore.WHITE+"1. Login")
        print ("2. Register")
        print ("3. Admin Panel") 
        print ("4. Forget Password") 
        print ("5. Exit")

        choice = input ("Choose: ")
        if choice == "1":
            user = login()
            if user:
                user_menu(user.username)
        
        elif choice == "2":
            register()

        elif choice == "3":
            password= input("Enter admin password: ")
            if password == ADMIN_PASSWORD:
                admin_menu()
            else:
                print(Fore.LIGHTRED_EX+ "Access denied.")


        elif choice == "4": #here forget password method
            forgot_password()

        elif choice == "5":
          print (Fore.LIGHTRED_EX+"SEE YOU SOON!")
          break  
        else:
            print (Fore.LIGHTRED_EX+"Invalid Choice")
#################################################################################
def user_menu(username: str): #user menu
    while True:
        print (Fore.WHITE+f"\nWelcome {username}! IN ArtMind CLI!")
        print("1. Start Session")
        print("2. Show Report")
        print("3. Logout")

        choice = input("Choose: ")

        if choice == "1":
          # start_session(username)
          start_session_menu(username) 
        elif choice == "2":
            show_report(username)
        
        elif choice == "3":
            break
        else:
            print (Fore.LIGHTRED_EX+"Invalid Choice")
######################################################
def forgot_password():

    username = input(Fore.WHITE+"Enter your username: ")

    try:
        with open(USER_FILE, "r") as f:
            data = json.load(f)

    except:
        print(Fore.LIGHTRED_EX+"Error loading users.")
        return

    for user in data["users"]:

        if user["username"] == username:

            answer = input(Fore.WHITE+"Security Question: What is your favorite color? ")

            if answer.lower() == user["security_answer"].lower():

                new_password = input("Enter new password: ")
                user["password"] = new_password

                with open(USER_FILE, "w") as f:
                    json.dump(data, f, indent=4)

                print(Fore.GREEN+"Password updated successfully.")
                return

            else:
                print(Fore.LIGHTRED_EX+"Wrong answer.")
                return

    print(Fore.LIGHTRED_EX+"User not found.")
if __name__ == "__main__":
    main_menu()
