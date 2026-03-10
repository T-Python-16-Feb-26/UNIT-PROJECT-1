# File: reports.py
# Description:
# This file generates a professional PDF report for a student.
# The report includes student name, points, skills progress,
# and a chart showing skill levels. It also adds the project logo.

import json
import matplotlib.pyplot as plt
from fpdf import FPDF
from core.config import DATA_FILE


# Method: generate_report
# Description:
# This function creates a PDF report for a specific student.
# It reads the student data, creates a progress chart,
# and saves the report as a PDF file.
#
# Arguments:
# student_name : the name of the student to generate the report for

def generate_report(student_name):

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            students = data["users"]

    except:
        print("Error reading student data")
        return

    if student_name not in students:
        print("Student not found")
        return

    else:

        student = students[student_name]
        points = student["points"]
        skills = student["skills"]

        if not skills:
            print("No skills to generate report")
            return

        elif skills:

            skill_names = list(skills.keys())
            skill_levels = list(skills.values())

            # Create chart
            plt.bar(skill_names, skill_levels)
            plt.title("Skills Progress")
            plt.xlabel("Skills")
            plt.ylabel("Level")
            plt.savefig("progress_chart.png")
            plt.close()

            try:

                pdf = FPDF()
                pdf.add_page()

                # Add logo
                #pdf.image("assets/logo.png", x=10, y=8, w=30)

                pdf.set_font("Arial", size=16)
                pdf.cell(200, 10, "Student Progress Report", ln=True, align="C")

                pdf.ln(10)

                pdf.set_font("Arial", size=12)

                pdf.cell(200, 10, f"Student Name: {student_name}", ln=True)
                pdf.cell(200, 10, f"Points: {points}", ln=True)

                pdf.ln(10)

                pdf.cell(200, 10, "Skills:", ln=True)

                for skill, level in skills.items():
                    pdf.cell(200, 10, f"{skill} : Level {level}", ln=True)

                pdf.ln(10)

                # Add chart
                pdf.image("progress_chart.png", x=30, w=150)

                pdf.output(f"{student_name}_report.pdf")

                print("Report generated successfully")

            except:
                print("Error creating PDF report")