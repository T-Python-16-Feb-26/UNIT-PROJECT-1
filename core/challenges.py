
# File: challenges.py
# Description:
# This file provides weekly challenges
# to motivate students to improve their skills.

import json
from core.config import DATA_FILE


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