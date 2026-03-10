 # File: challenges.py
# Description:
# This file provides weekly challenges
# to motivate students to improve their skills.

import json
from config import DATA_FILE


# Method: show_challenge
# Description:
# This function shows a weekly challenge
# depending on the student's points.
#
# Arguments:
# student_name : the name of the student

def show_challenge(student_name):

    with open(DATA_FILE, "r") as file:
        students = json.load(file)

    points = students[student_name]["points"]

    if points < 5:
        print("Weekly Challenge: Gain 5 points")

    elif points < 10:
        print("Good progress! Try gaining more points")

    else:
        print("Excellent work! Keep going")


      # Method: get_badge
# Description:
# Assign badge based on student points
# Arguments:
# student_name : student name

def get_badge(student_name):

    from utils import load_data

    data = load_data()

    points = data[student_name]["points"]

    if points < 5:
        badge = "Beginner Badge"

    elif points < 10:
        badge = "Intermediate Badge"

    else:
        badge = "Advanced Badge"

    print("Badge:", badge)
    return badge  

  # Method: adaptive_challenge
# Description:
# This function generates a challenge level depending on student performance.
#
# Arguments:
# student_name : name of student

def adaptive_challenge(student_name):

    from utils import load_data

    data = load_data()

    if student_name not in data:
        print("Student not found")
        return

    points = data[student_name]["points"]

    if points < 5:
        print("Adaptive Challenge: Solve 1 easy exercise")

    elif points < 10:
        print("Adaptive Challenge: Solve 2 medium exercises")

    else:
        print("Adaptive Challenge: Solve 1 advanced coding challenge")  