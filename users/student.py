import json
import os
from dotenv import load_dotenv

load_dotenv()


class Student:
    '''
    Represent a student user, track progress, and mark memorized verses.
    '''
    def __init__(self, username, password):
        '''
        Initialize a student object with username and password.
        '''
        self.username = username
        self.password = password

    def mark_verse(self, surah, start, end):
        '''
        Mark a range of verses as memorized for the student.
        '''
        progress_file = os.getenv("PROGRESS_FILE")

        try:
            with open(progress_file, "r") as f:
                data = json.load(f)
        except:
            data = {}

        if self.username not in data:
            data[self.username] = []

        data[self.username].append({
            "surah": surah,
            "start": start,
            "end": end
        })

        with open(progress_file, "w") as f:
            json.dump(data, f, indent=4)