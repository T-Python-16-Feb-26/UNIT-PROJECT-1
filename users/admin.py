import json
import os
from dotenv import load_dotenv

load_dotenv()


class Admin:
    '''
    Represent teacher/admin who can view students and assign reviews.
    '''
    def __init__(self, username, password):
        '''
        Check admin credentials from environment variables.
        '''
        admin_user = os.getenv("ADMIN_USERNAME")
        admin_pass = os.getenv("ADMIN_PASSWORD")

        if username != admin_user or password != admin_pass:

            raise ValueError("Invalid admin login")

    def list_students(self):
        '''
        List all students who have progress.
        '''
        file = os.getenv("PROGRESS_FILE")

        try:
            with open(file) as f:
                data = json.load(f)

            for student in data:
                print(student)

        except:
            print("No students found.")

    def recommend_for_student(self, student, surah, start, end):
        '''
        Assign a review (surah + ayah range) to a student.
        '''
        file = os.getenv("REVIEWS_FILE")

        try:
            with open(file) as f:
                data = json.load(f)
        except:
            data = {}

        data[student] = {
            "surah": surah,
            "start": start,
            "end": end
        }

        with open(file, "w") as f:
            json.dump(data, f, indent=4)

        print("Review assigned successfully.")