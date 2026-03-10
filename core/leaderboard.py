# File:core/leaderboard.py
# Description: Shows the leaderboard for students, safe for admin or user

import json

DATA_FILE = "data/students.json"

def show_leaderboard(role):
    """
    Show the leaderboard for all students.
    
    Arguments:
    - role: string, either 'user' or 'admin'
    
    Behavior:
    - Sorts students by points descending
    - Prints leaderboard
    - Waits for Enter before returning (no infinite loop)
    """
    try:
        # Load students data
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            users = data.get("users", {})

        # Filter only students
        students = [(name, info["points"]) for name, info in users.items() if info.get("role","").lower() == "student"]

        # Sort descending by points
        sorted_students = sorted(students, key=lambda x: x[1], reverse=True)

        print("\n===== Leaderboard =====")
        if not sorted_students:
            print("No students found.")
        else:
            for rank, (name, points) in enumerate(sorted_students, start=1):
                print(f"{rank}. {name} - {points} points")

        # Extra note for admin
        if role == "admin":
            print("\n(Admin view)")

        # Wait for Enter to go back to main menu
        input("\nPress Enter to return to the Main Menu...")

    except FileNotFoundError:
        print(f"Error: {DATA_FILE} not found. Make sure the file exists.")
    except Exception as e:
        print(f"Unexpected error in Leaderboard: {e}")
