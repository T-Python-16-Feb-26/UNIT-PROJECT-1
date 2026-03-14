import json
import time
USER_FILE = "users.json"


def save_user_mood(username, mood):
    with open (USER_FILE, "r") as f:
        data = json.load(f)
        
    for user in data["users"]:
        if user["username"] == username:

            if "mood_history" not in user:
                user["mood_history"] = []
            user["mood_history"].append(mood)

    with open(USER_FILE, "w")as f:
        json.dump(data,f,indent = 4)


def add_points(username):  #نظام النقاط كلما زادت الجلسات زادت النقاط
    

    with open(USER_FILE, "r") as f:
        data = json.load(f)

    for user in data["users"]:

        if user["username"] == username:

            user["points"] = user.get("points", 0) + 10

            points = user["points"]

            if points >= 1000:
                user["membership"] = "VIP"
            elif points >= 600:
                user["membership"] = "Diamond"
            elif points >= 400:
                user["membership"] = "Platinum"
            elif points >= 200:
                user["membership"] = "Gold"
            elif points >= 100:
                user["membership"] = "Silver"
            elif points >= 50:
                user["membership"] = "Bronze"
            else:
                user["membership"] = "Beginner"

          #  print("\nYou earned 10 points!")
            print("Total points:", user["points"])
            print("Membership:", user["membership"])

    with open(USER_FILE, "w") as f:
        json.dump(data, f, indent=4)
