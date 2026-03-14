import json
from typing import Dict
from user_manager import add_points
from colorama import Fore

USER_FILE = "users.json"

def load_users()-> Dict:
    try:
        with open (USER_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return {"users": []}
    
def show_report(username: str) -> None:
    users = load_users()

    for user in users["users"]:
        if user["username"] == username:

            sessions = user["sessions"]

            if not sessions:
                print("No sessions yet.")
                return

            # حساب المتوسطات
            lighting_avg = sum(s.get("lighting_score", 0) for s in sessions) / len(sessions)
            proportion_avg = sum(s.get("proportion_score",0 ) for s in sessions) / len(sessions)
            satisfaction_avg = sum(s.get("satisfaction",0) for s in sessions) / len(sessions)

            # وضع المهارات في قاموس
            skills = {
                "Lighting": lighting_avg,
                "Proportion": proportion_avg,
                "Satisfaction": satisfaction_avg
            }

            max_value = max(skills.values())
            min_value = min(skills.values())

            strongest = []
            weakest = []
            
            for skill, value in skills.items():
                if value == max_value:
                    strongest.append(skill)
                if value == min_value:
                    weakest.append(skill)
            if max_value == min_value:
                strongest_text = "All balanced!"
                weakest_text = "All balanced!"
            else:
                #if len(strongest) == 1:
                strongest_text = ", ".join(strongest)
                weakest_text = ", ".join(weakest)
                #if len(weakest) == 1:
                    #print("\n weakest skill:", weakest[0])
                    #print("\n weakest skills: ", ", ".join(weakest))

          
            # طباعة التقرير
            print(Fore.CYAN+ "----------------------------------------------------- Final Report -----------------------------------------------------")
            print (Fore.CYAN+ f"{'Sessions':<10}{'Level':<15}{'points':<10}{'Membership':<15}{'Light AVG':<12}{'Prop AVG':<12}{'Sat AVG':<12}{'Strongest':<20}{'Weakest':<20}")
            print(Fore.CYAN+"-"*120)
            print(Fore.WHITE+f"{len(sessions):<10}{user['level']:<15}{user.get('points',0):<10}{user.get('membership', 'beginner'):<15}{round(lighting_avg,2):<12}{round(proportion_avg,2):<12}{round(satisfaction_avg,2):<12}{strongest_text:<20}{weakest_text:<20}")
            return""" print("Sessions:", len(sessions))
            print("Level:", user["level"])
            #add_points(username)
            print("Lighting AVG:", round(lighting_avg, 2))
            print("Proportion AVG:", round(proportion_avg, 2))
            print("Satisfaction AVG:", round(satisfaction_avg, 2))
            print("Strongest Skill:", strongest_text)
            print("Weakest Skill:", weakest_text)"""
