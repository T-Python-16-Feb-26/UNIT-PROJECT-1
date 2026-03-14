import json
import time
from datetime import datetime
from colorama import Fore
from typing import Dict
import threading
from mood_engine import generate_scene 
from level_system import check_promotion , save_users
from user_manager import add_points

USER_FILE = "users.json"
def load_users() -> Dict:
    try: 
        with open (USER_FILE, "r") as f:
            return json.load(f)
    except Exception :
       return {"users" :[]}

stop_session = False
pause_timer = False


def listen_for_cancel():
    global stop_session, pause_timer

    while not stop_session:
        key = input().lower()

        if key == "c":
            pause_timer = True

            confirm = input(Fore.LIGHTRED_EX+"Are you sure you want to cancel session? (yes/no): ")

            if confirm.lower() == "yes":
                stop_session = True
                return
            else:
                pause_timer = False

def count_down(mintues: int) -> None:#mintues

    global stop_session, pause_timer

    stop_session = False
    pause_timer = False

    total_seconds = mintues * 60 #mintues

    print(Fore.LIGHTGREEN_EX+ "\nSession started!")
    print(Fore.LIGHTBLUE_EX+"Press C + Enter anytime to cancel\n")

    cancel_thread = threading.Thread(target=listen_for_cancel)
    cancel_thread.daemon = True
    cancel_thread.start()

    while total_seconds > 0 and not stop_session:

        if pause_timer:
            time.sleep(0.3)
            continue
        
        mins = total_seconds // 60
        secs = total_seconds % 60

        print(f"Time Left: {mins:02}:{secs:02}", end="\r")

        time.sleep(1)
        total_seconds -= 1

    if stop_session:
        print(Fore.LIGHTRED_EX+"\nSession cancelled.")
    else:
        print(Fore.LIGHTRED_EX+"\nSession End!")
    stop_session = True

def start_session(username: str) -> None:

    users = load_users()

    for user in users["users"]:

        if user["username"] == username:

            idea, description = generate_scene()

            print("\nIdea: ", idea)
            print("Description: ", description)

            try:
                duration = int(input(Fore.WHITE+ "Enter session duration: "))##########################################
            except ValueError:
                print(Fore.RED+"Invalid input... Default 1 mintue.")
                mintues = 1

            print ("\nChoose time unit: ")
            print ("1. Mintues")
            print ("2. hours")

            choice = input("choose: ")
          
            if choice == "1":
                        mintues = duration #mintes
            elif choice == "2":
                       mintues = duration *60 #mintues
            else:
                        print ("Invalid choice") 
            count_down(int(mintues))    #mintues
            try:
                lighting = get_rating(Fore.WHITE+"Lighting  ")
                proportion = get_rating(Fore.WHITE+"Proportion  ")
                satisfaction = get_rating(Fore.WHITE+"Satsfication  ")
                check_level(lighting, proportion, satisfaction, user)
              #  add_points(username)
               # print(Fore.LIGHTGREEN_EX+" You earned +10 points! ")

            except ValueError:
                print(Fore.RED+"Invalid rating. Default 5")
                lighting = proportion = satisfaction = 5

            session_data = {
                "date": str(datetime.now()),
                "idea": idea,
                "lighting_score": lighting,
                "proportion_score": proportion,
                "satisfaction": satisfaction,
                "duration": mintues
            }

            user["sessions"].append(session_data)
            save_users(users)
            add_points(username)
            print(Fore.LIGHTGREEN_EX+" You earned +10 points! ")
            check_promotion(username)
            return
        
def check_level(avg_lighting, avg_proportion, avg_satisfaction, user):

    avg = (avg_lighting + avg_proportion + avg_satisfaction) / 3

    if avg >= 7 and user["level"] == "beginner":

        user["level"] = "intermediate"

        print("\n               🎉Congratulations!")
        print(Fore.WHITE+"You have been promoted to ",Fore.LIGHTBLUE_EX+"INTERMEDIATE" ,Fore.WHITE+"level!")

    elif avg >= 9 and user["level"] == "intermediate":

        user["level"] = "advanced"

        print("\n               🏆Amazing!")
        print(Fore.WHITE+"You reached",Fore.LIGHTBLUE_EX+ "ADVANCED" ,Fore.WHITE+"level!")

def get_rating(skill_name): #هذه الداله تمنع المستخدم من ادخال تقييم اكثر من 10

    while True:

        try:
            rating = int(input(Fore.WHITE+f"Rate {skill_name}/10: "))

            if rating > 10 or rating < 0:
                print(Fore.LIGHTRED_EX+"Invalid input.",  Fore.WHITE+" Please enter a number from 0 to 10.")

            else:
                return rating

        except ValueError:
            print(Fore.LIGHTRED_EX+"Invalid input. ", Fore.WHITE+" Please enter a number.")
