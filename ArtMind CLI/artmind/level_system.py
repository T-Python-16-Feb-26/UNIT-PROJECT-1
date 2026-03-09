import json
from typing import Dict
from notification import new_level


LEVELS_FILE = "levels.json"
USER_FILE = "users.json"


def load_levels() -> Dict:
    try:
        with open(LEVELS_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return {}


def load_users() -> Dict:
    try:
        with open(USER_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return {"users": []}


def save_users(data: Dict) -> None:
    try:
        with open(USER_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Save error: {e}")


def calculate_average(sessions: list) -> float:
    try:
        if not sessions:
            return 0.0

        avg = lambda key: sum(s[key] for s in sessions) / len(sessions)
        overall = (
            avg("lighting_score") +
            avg("proportion_score") +
            avg("satisfaction")
        ) / 3

        return round(overall, 2)

    except Exception:
        return 0.0


def check_promotion(username: str) -> None:
    levels = load_levels()
    users = load_users()

    for user in users["users"]:
        if user["username"] == username:

            sessions_count = len(user["sessions"])
            avg_rating = calculate_average(user["sessions"])

            current_level = user["level"]

            for level_name, conditions in levels.items():
                if (
                    sessions_count >= conditions["min_sessions"]
                    and avg_rating >= conditions["min_avg_rating"]
                ):
                    if level_name != current_level:
                        user["level"] = level_name
                        new_level(level_name)
                        break
            save_users(users)
            return