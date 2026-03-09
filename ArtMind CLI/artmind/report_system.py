import json
from typing import Dict
from user_manager import add_points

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
            lighting_avg = sum(s["lighting_score"] for s in sessions) / len(sessions)
            proportion_avg = sum(s["proportion_score"] for s in sessions) / len(sessions)
            satisfaction_avg = sum(s["satisfaction"] for s in sessions) / len(sessions)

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
                print("\nAll skills are balanced!")
            else:
                if len(strongest) == 1:
                    print("\n strongest skill: ", strongest[0])
                    print("\n strongest skills: ", ", ".join(strongest))
                #if len(weakest) == 1:
                    #print("\n weakest skill:", weakest[0])
                    #print("\n weakest skills: ", ", ".join(weakest))

          
            # طباعة التقرير
            print("\n=== Final Report ===")
            print("Sessions:", len(sessions))
            print("Level:", user["level"])
            add_points(username)
            print("Lighting AVG:", round(lighting_avg, 2))
            print("Proportion AVG:", round(proportion_avg, 2))
            print("Satisfaction AVG:", round(satisfaction_avg, 2))
            print("Weakest Skill:", weakest)
            print("Strongest Skill:", strongest)

            return
        