import json
import os
from dotenv import load_dotenv
from colorama import Fore

load_dotenv()


class ProgressTracker:
    '''
    Show saved progress for a student with surah names and ayah ranges.
    '''
    def __init__(self, student, quran):

        self.student = student
        self.quran = quran

    def show_progress(self):
        '''
        Display all memorized verses for this student.
        '''
        file = os.getenv("PROGRESS_FILE")

        try:

            with open(file) as f:

                data = json.load(f)

        except:

            print("No progress yet.")
            return

        if self.student.username not in data:

            print("No memorization yet.")
            return

        for item in data[self.student.username]:

            surah_name = self.quran.get_surah_name(item["surah"])

            print(Fore.GREEN + f"{surah_name} | Ayah {item['start']} → {item['end']}")