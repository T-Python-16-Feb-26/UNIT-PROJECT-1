"""""
 Weekly Challenges Module - Tuwaiq Smart Path  
"""

import json
import os
from datetime import datetime, timedelta


DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "students.json")


# ──────────────────────────────────────────────
#  Helper: load / save students
# ──────────────────────────────────────────────

def load_students():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_students(students: dict):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=4)


# ──────────────────────────────────────────────
#  Weekly challenge bank
# ──────────────────────────────────────────────

WEEKLY_CHALLENGES = [
    {
        "id": "wc_001",
        "title": "Python Basics Challenge",
        "description": "Write a program that calculates the sum of a list using list comprehension",
        "difficulty": "Easy",
        "points": 50,
        "category": "Python",
    },
    {
        "id": "wc_002",
        "title": "Algorithms Challenge",
        "description": "Implement Bubble Sort from scratch without using sort()",
        "difficulty": "Medium",
        "points": 100,
        "category": "Algorithms",
    },
    {
        "id": "wc_003",
        "title": "Database Challenge",
        "description": "Create a SQLite database, insert 5 records, and retrieve them",
        "difficulty": "Medium",
        "points": 120,
        "category": "Database",
    },
    {
        "id": "wc_004",
        "title": "API Challenge",
        "description": "Use the requests library to fetch data from a public API and display it formatted",
        "difficulty": "Advanced",
        "points": 150,
        "category": "Web",
    },
    {
        "id": "wc_005",
        "title": "OOP Challenge",
        "description": "Build a simple bank system using Object-Oriented Programming principles",
        "difficulty": "Advanced",
        "points": 200,
        "category": "Python",
    },
]


# ──────────────────────────────────────────────
#  Get current week number
# ──────────────────────────────────────────────

def get_current_week() -> int:
    return datetime.now().isocalendar()[1]


def get_week_range() -> str:
    today = datetime.now()
    start = today - timedelta(days=today.weekday())
    end = start + timedelta(days=6)
    return f"{start.strftime('%Y-%m-%d')} -> {end.strftime('%Y-%m-%d')}"


# ──────────────────────────────────────────────
#  Display challenges
# ──────────────────────────────────────────────

def display_weekly_challenges(email: str):
    students = load_students()
    student = students.get(email, {})
    completed = student.get("completed_challenges", [])
    week = get_current_week()

    print("\n" + "=" * 55)
    print(f"  Weekly Challenges  |  Week {week}")
    print(f"  {get_week_range()}")
    print("=" * 55)

    for i, ch in enumerate(WEEKLY_CHALLENGES, 1):
        status = "[DONE]" if ch["id"] in completed else "[    ]"
        diff_tag = {"Easy": "[E]", "Medium": "[M]", "Advanced": "[A]"}.get(ch["difficulty"], "[ ]")
        print(f"\n  {status} [{i}] {ch['title']}")
        print(f"       Description : {ch['description']}")
        print(f"       {diff_tag} Difficulty: {ch['difficulty']}  |  Points: {ch['points']}  |  Category: {ch['category']}")

    total = len(WEEKLY_CHALLENGES)
    done = sum(1 for ch in WEEKLY_CHALLENGES if ch["id"] in completed)
    print(f"\n  Progress: {done}/{total} challenges completed")
    print("=" * 55)


# ──────────────────────────────────────────────
#  Complete a challenge
# ──────────────────────────────────────────────

def complete_challenge(email: str):
    students = load_students()

    if email not in students:
        print("Error: User not found.")
        return

    display_weekly_challenges(email)
    completed = students[email].get("completed_challenges", [])

    try:
        choice = int(input("\nEnter the challenge number you completed (0 to cancel): "))
    except ValueError:
        print("Error: Invalid input.")
        return

    if choice == 0:
        return

    if choice < 1 or choice > len(WEEKLY_CHALLENGES):
        print("Error: Invalid challenge number.")
        return

    challenge = WEEKLY_CHALLENGES[choice - 1]

    if challenge["id"] in completed:
        print("Warning: You have already completed this challenge!")
        return

    completed.append(challenge["id"])
    students[email]["completed_challenges"] = completed
    students[email]["points"] = students[email].get("points", 0) + challenge["points"]
    save_students(students)

    print(f"\nGreat job! You completed: {challenge['title']}")
    print(f"You earned {challenge['points']} points!")
    print(f"Total points: {students[email]['points']}")


# ──────────────────────────────────────────────
#  Weekly summary (for leaderboard / reports)
# ──────────────────────────────────────────────

def get_weekly_summary(email: str) -> dict:
    students = load_students()
    student = students.get(email, {})
    completed_ids = student.get("completed_challenges", [])
    completed = [ch for ch in WEEKLY_CHALLENGES if ch["id"] in completed_ids]
    total_points = sum(ch["points"] for ch in completed)

    return {
        "week": get_current_week(),
        "completed_count": len(completed),
        "total_challenges": len(WEEKLY_CHALLENGES),
        "points_earned": total_points,
        "completed_titles": [ch["title"] for ch in completed],
    }


# ──────────────────────────────────────────────
#  Reset weekly challenges (admin)
# ──────────────────────────────────────────────

def reset_weekly_challenges():
    students = load_students()
    for email in students:
        students[email]["completed_challenges"] = []
    save_students(students)
    print("All weekly challenges have been reset.")


# ──────────────────────────────────────────────
#  Main menu
# ──────────────────────────────────────────────

def weekly_challenges_menu(email: str):
    while True:
        print("\n" + "=" * 40)
        print("  Weekly Challenges Menu")
        print("=" * 40)
        print("  1. View Challenges")
        print("  2. Mark Challenge as Completed")
        print("  3. Weekly Summary")
        print("  0. Back")
        print("=" * 40)

        choice = input("Choose: ").strip()

        if choice == "1":
            display_weekly_challenges(email)
        elif choice == "2":
            complete_challenge(email)
        elif choice == "3":
            summary = get_weekly_summary(email)
            print(f"\nWeek {summary['week']} Summary:")
            print(f"  Completed : {summary['completed_count']}/{summary['total_challenges']}")
            print(f"  Points    : {summary['points_earned']}")
            if summary["completed_titles"]:
                print("  Completed Challenges:")
                for t in summary["completed_titles"]:
                    print(f"    - {t}")
        elif choice == "0":
            break
        else:
            print("Error: Invalid choice.")


# ──────────────────────────────────────────────
#  Entry point
# ──────────────────────────────────────────────

if __name__ == "__main__":
    weekly_challenges_menu("test@example.com")