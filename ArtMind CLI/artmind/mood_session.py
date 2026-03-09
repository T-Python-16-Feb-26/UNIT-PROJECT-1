import json
import os
from colorama import Fore
from session_manager import count_down, get_rating
from user_manager import save_user_mood, add_points



BASE_DIR = os.path.dirname(__file__)
USER_MOOD = os.path.join(BASE_DIR, "moods.json")
"""
def start_session2(username):
    try:
     duration = int(input(Fore.WHITE+ "Enter session duration: "))##########################################
    except ValueError:
                print(Fore.RED+"Invalid input... Default 1 mintue.")
                mintues = 1

    print ("\nChoose time unit: ")
    print ("1. seconds")
    print ("2. Mintues")
    print ("3. hours")

    choice = input("choose: ")
    if choice == "1":
                       # hours = int(input("Enter number of hours: "))
                        mintues = duration /60
    elif choice == "2":
                       # mintues = int(input("Enter number of mintues: "))
                        mintues = duration
    elif choice == "3":
                      #  seconds = int(input("Enter number of seconds: "))
                       mintues = duration *60
    else:
                        print ("Invalid choice") 
    count_down(int(mintues))   
"""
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

