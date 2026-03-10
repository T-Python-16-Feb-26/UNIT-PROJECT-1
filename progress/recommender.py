import json
import os
from dotenv import load_dotenv
from colorama import Fore
import arabic_reshaper
from bidi.algorithm import get_display

load_dotenv()

def reshape_arabic(text):
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)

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

        choice = input("Do you want to display the verses? (y/n): ").strip().lower()
        if choice == "y":
            surah = self.quran.surahs.get(str(r["surah"]))
            if surah:
                print(Fore.GREEN + reshape_arabic(f"\nسورة {reshape_arabic(surah_name)}:"))
                for idx in range(r["start"], r["end"] + 1):
                    verse_text = surah["verses"][idx - 1]  
                    print(Fore.GREEN + reshape_arabic(f"{idx}. {verse_text}"))
            else:
                print("Surah not found.")
        else:
            print("Verses display cancelled.")