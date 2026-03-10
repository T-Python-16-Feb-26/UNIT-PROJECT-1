# File: core/dashboard.py
# Description:
# This file displays a rich and colorful terminal dashboard for a student.
# It shows student info, animated skill bars, ASCII art avatar,
# motivational message based on points, leaderboard rank, and progress indicator.

import json
import time
from core.config import DATA_FILE


# ─────────────────────────────────────────
# Method: get_avatar
# Description:
#   Returns an ASCII art avatar based on the student's points level.
# Arguments:
#   points (int): the student's total points
# Returns:
#   str: multi-line ASCII art string
# ─────────────────────────────────────────
def get_avatar(points):
    if points >= 60:
        return """
    ⭐⭐⭐⭐⭐
      (•‿•)
     /|   |\\
      |   |
     / \\ / \\
  [ TOP STUDENT ]"""
    elif points >= 45:
        return """
    ⭐⭐⭐
      (^‿^)
     /|   |\\
      |   |
     / \\ / \\
  [ RISING STAR ]"""
    else:
        return """
    ⭐
      (•_•)
     /|   |\\
      |   |
     / \\ / \\
  [ KEEP GOING ]"""


# ─────────────────────────────────────────
# Method: get_motivation
# Description:
#   Returns a motivational message based on the student's points.
# Arguments:
#   points (int): the student's total points
# Returns:
#   str: motivational message
# ─────────────────────────────────────────
def get_motivation(points):
    if points >= 60:
        return "🏆 Excellent! You are at the top of your class!"
    elif points >= 50:
        return "🔥 Great work! Keep pushing forward!"
    elif points >= 40:
        return "💪 Good progress! You are improving every day!"
    else:
        return "🌱 Keep going! Every expert was once a beginner!"


# ─────────────────────────────────────────
# Method: get_rank
# Description:
#   Finds the student's rank among all students by points.
# Arguments:
#   username (str): the student's name
#   users    (dict): all users from students.json
# Returns:
#   tuple: (rank: int, total: int)
# ─────────────────────────────────────────
def get_rank(username, users):
    students = [
        (name, info["points"])
        for name, info in users.items()
        if info.get("role", "").lower() == "student"
    ]
    sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
    for i, (name, _) in enumerate(sorted_students, start=1):
        if name == username:
            return i, len(sorted_students)
    return None, len(sorted_students)


# ─────────────────────────────────────────
# Method: draw_skill_bar
# Description:
#   Draws a colored animated progress bar for a skill level.
# Arguments:
#   skill_name  (str): name of the skill
#   level       (int): skill level from 0 to 100
# ─────────────────────────────────────────
def draw_skill_bar(skill_name, level):
    bar_length = 30
    filled = int((level / 100) * bar_length)
    empty = bar_length - filled

    if level >= 80:
        color = "\033[92m"
        emoji = "🟢"
    elif level >= 60:
        color = "\033[93m"
        emoji = "🟡"
    else:
        color = "\033[91m"
        emoji = "🔴"

    reset = "\033[0m"
    bar = color + "█" * filled + "░" * empty + reset
    print(f"  {emoji} {skill_name:<20} [{bar}] {level}%")
    time.sleep(0.1)


# ─────────────────────────────────────────
# Method: draw_points_progress
# Description:
#   Draws a visual points progress bar out of 100.
# Arguments:
#   points (int): the student's total points
# ─────────────────────────────────────────
def draw_points_progress(points):
    max_points = 100
    bar_length = 40
    filled = int((points / max_points) * bar_length)
    empty = bar_length - filled
    bar = "\033[96m" + "▓" * filled + "░" * empty + "\033[0m"
    print(f"\n  Points Progress: [{bar}] {points}/{max_points}")


# ─────────────────────────────────────────
# Method: show_dashboard
# Description:
#   Main dashboard function. Loads student data and displays:
#   - ASCII avatar based on performance
#   - Student basic info (ID, email, role)
#   - Points progress bar
#   - Leaderboard rank
#   - Animated skill bars with colors
#   - Motivational message
# Arguments:
#   username (str): the logged-in student's username
# ─────────────────────────────────────────
def show_dashboard(username):
    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            users = data.get("users", {})

        if username not in users:
            print("❌ Student not found.")
            return

        student = users[username]
        skills  = student.get("skills", {})
        points  = student.get("points", 0)
        role    = student.get("role", "Student")

        print("\n" + "═" * 55)
        print("          🎓  TUWAIQ SMART PATH  🎓")
        print("              Student Dashboard")
        print("═" * 55)

        print(get_avatar(points))

        print("\n" + "─" * 55)
        print("  📋 STUDENT INFO")
        print("─" * 55)
        print(f"  👤 Name   : {username}")
        print(f"  🆔 ID     : {student.get('id', 'N/A')}")
        print(f"  📧 Email  : {student.get('email', 'N/A')}")
        print(f"  🎭 Role   : {role}")

        print("\n" + "─" * 55)
        print("  🏅 POINTS & RANK")
        print("─" * 55)
        draw_points_progress(points)

        rank, total = get_rank(username, users)
        if rank:
            medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else "🎖️"
            print(f"\n  {medal} Leaderboard Rank: #{rank} out of {total} students")

        print("\n" + "─" * 55)
        print("  📊 SKILLS PROGRESS")
        print("─" * 55)
        if skills:
            print()
            for skill, level in skills.items():
                draw_skill_bar(skill, level)
            avg = sum(skills.values()) // len(skills)
            print(f"\n  📈 Average Skill Level: {avg}%")
        else:
            print("  No skills recorded yet.")

        print("\n" + "─" * 55)
        print(f"  {get_motivation(points)}")
        print("═" * 55)

        input("\n  Press Enter to return to Main Menu...")

    except FileNotFoundError:
        print("❌ Error: students.json not found.")
    except KeyError as e:
        print(f"❌ Error: Missing data field - {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")