import json
import os
from dotenv import load_dotenv
from colorama import Fore

load_dotenv()


class Recommender:
    '''
    Show review assigned by admin for today.
    '''
    def __init__(self, student, quran):

        self.student = student
        self.quran = quran

    def recommend(self):
        '''
        Print review (surah + ayah range) for the student.
        '''
        file = os.getenv("REVIEWS_FILE")

        try:

            with open(file) as f:

                data = json.load(f)

        except:

            print("No review today.")
            return

        if self.student.username not in data:

            print("No review today.")
            return

        r = data[self.student.username]

        surah_name = self.quran.get_surah_name(r["surah"])

        print(Fore.YELLOW + "\nYour Review")

        print(f"{surah_name}")
        print(f"Ayah {r['start']} → {r['end']}")