 #file: core/admin.py
# Description:
# This file handles all admin management features for students.
# Admin can view, add, edit points, and delete students.

import json
from core.config import DATA_FILE


# ─────────────────────────────────────────
# Method: load_data
# Description:
#   Loads and returns student data from JSON file.
# Returns:
#   dict: full data dictionary
# ─────────────────────────────────────────
def load_data():
    with open(DATA_FILE, "r") as file:
        return json.load(file)


# ─────────────────────────────────────────
# Method: save_data
# Description:
#   Saves updated data back to JSON file.
# Arguments:
#   data (dict): the full data dictionary to save
# ─────────────────────────────────────────
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)


# ─────────────────────────────────────────
# Method: view_all_students
# Description:
#   Displays all students with their ID, points, and email.
# Arguments:
#   users (dict): all users from students.json
# ─────────────────────────────────────────
def view_all_students(users):
    students = {
        name: info for name, info in users.items()
        if info.get("role", "").lower() == "student"
    }
    if not students:
        print("  No students found.")
        return
    print(f"\n  {'#':<5} {'Name':<15} {'ID':<10} {'Points':<10} {'Email'}")
    print("  " + "─" * 55)
    for i, (name, info) in enumerate(students.items(), start=1):
        print(f"  {i:<5} {name:<15} {info['id']:<10} {info['points']:<10} {info['email']}")


# ─────────────────────────────────────────
# Method: add_student
# Description:
#   Adds a new student to the JSON file.
# Arguments:
#   data (dict): full data dictionary
# ─────────────────────────────────────────
def add_student(data):
    print("\n  ── Add New Student ──")
    name = input("  Enter student name: ").strip()
    if name in data["users"]:
        print("  ❌ Student already exists!")
        return
    student_id = input("  Enter student ID (e.g. S1005): ").strip()
    email = input("  Enter student email: ").strip()
    password = input("  Enter student password: ").strip()

    data["users"][name] = {
        "id": student_id,
        "email": email,
        "role": "Student",
        "password": password,
        "points": 0,
        "skills": {
            "Python": 0,
            "Problem Solving": 0,
            "Projects": 0,
            "Teamwork": 0
        }
    }
    save_data(data)
    print(f"  ✅ Student '{name}' added successfully!")


# ─────────────────────────────────────────
# Method: edit_student_points
# Description:
#   Updates the points of an existing student.
# Arguments:
#   data (dict): full data dictionary
# ─────────────────────────────────────────
def edit_student_points(data):
    print("\n  ── Edit Student Points ──")
    name = input("  Enter student name: ").strip()
    if name not in data["users"]:
        print("  ❌ Student not found!")
        return
    try:
        new_points = int(input(f"  Enter new points for {name}: ").strip())
        data["users"][name]["points"] = new_points
        save_data(data)
        print(f"  ✅ Points updated to {new_points} for '{name}'!")
    except ValueError:
        print("  ❌ Invalid points value!")


# ─────────────────────────────────────────
# Method: delete_student
# Description:
#   Deletes a student from the JSON file.
# Arguments:
#   data (dict): full data dictionary
# ─────────────────────────────────────────
def delete_student(data):
    print("\n  ── Delete Student ──")
    name = input("  Enter student name to delete: ").strip()
    if name not in data["users"]:
        print("  ❌ Student not found!")
        return
    confirm = input(f"  Are you sure you want to delete '{name}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        del data["users"][name]
        save_data(data)
        print(f"  ✅ Student '{name}' deleted successfully!")
    else:
        print("  ❌ Deletion cancelled.")


# ─────────────────────────────────────────
# Method: manage_students
# Description:
#   Main admin management menu. Allows admin to:
#   - View all students
#   - Add a new student
#   - Edit student points
#   - Delete a student
# ─────────────────────────────────────────
def manage_students():
    try:
        while True:
            print("\n" + "═" * 45)
            print("       👑 Admin - Manage Students")
            print("═" * 45)
            print("  1. View All Students")
            print("  2. Add New Student")
            print("  3. Edit Student Points")
            print("  4. Delete Student")
            print("  5. Back to Main Menu")
            print("─" * 45)

            choice = input("  Choose option: ").strip()

            data = load_data()
            users = data.get("users", {})

            if choice == "1":
                view_all_students(users)
                input("\n  Press Enter to continue...")
            elif choice == "2":
                add_student(data)
            elif choice == "3":
                edit_student_points(data)
            elif choice == "4":
                delete_student(data)
            elif choice == "5":
                break
            else:
                print("  ❌ Invalid option!")

    except FileNotFoundError:
        print("❌ Error: students.json not found.")
    except KeyError as e:
        print(f"❌ Error: Missing data - {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")