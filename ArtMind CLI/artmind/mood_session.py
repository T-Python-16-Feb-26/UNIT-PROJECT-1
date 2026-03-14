import json
import os
from datetime import datetime
from colorama import Fore
from session_manager import count_down, get_rating, load_users
from user_manager import save_user_mood, add_points
from level_system import save_users
from datetime import datetime


BASE_DIR = os.path.dirname(__file__)
USER_MOOD = os.path.join(BASE_DIR, "moods.json")

def mood_drawing_session(username):

    print("\n Mood Based Drawing")

    print("\nThese colors were carefully selected to improve your mood.")
    print("Studies in color psychology show that certain colors")
    print("can help promote calmness and relaxation.")

    with open(USER_MOOD, "r") as file:
        moods = json.load(file)

    print("\nHow do you feel today? ")

    mood_list = list(moods.keys())

    while True:
        for i, mood in enumerate(mood_list, 1):
            print(i, "-", mood)
        try: 
            choice = int(input("Choose your mood: "))
            if 1<= choice <= len(mood_list):
                break
            else: 
                print(Fore.RED+"invalid input.")
        except ValueError:
            print(Fore.RED+"invalid input.")
    selected_mood = mood_list[choice - 1]
    save_user_mood(username, selected_mood)
    colors = moods[selected_mood]

    print("\nYour mood:", selected_mood)

    print("\nSuggested colors:")

    for color in colors:
        print("-", color)

    print("\nStart drawing using these colors!")
     # start_session(username) مايصلح احط هذا الاستدعاء لان فيه توليد فكره 
    minutes = int(input(Fore.WHITE+"Enter session duration (mintues): "))
 
    count_down(minutes)
    print(Fore.RED+"session ended!", Fore.WHITE+" please rate your drawing. ")
    lighting = get_rating("Lighting")
    proportion = get_rating("Proportion")
    satisfaction = get_rating("Satisfaction")
    add_points(username)
    print(Fore.LIGHTGREEN_EX+" You earned +10 points! ")

    users = load_users()

    for user in users["users"]:
        if user ["username"] == username:
            session_data = {
                "date": str(datetime.now()),
                "mood": selected_mood,
                "lighting_score": lighting,
                "proportion_score": proportion,
                "satisfaction": satisfaction,
                "duration": minutes
            }
            user["sessions"].append(session_data)
    save_users(users)

