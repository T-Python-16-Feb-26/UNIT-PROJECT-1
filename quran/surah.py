import json
import os
from dotenv import load_dotenv
from colorama import Fore
from core.utils import arabic

load_dotenv()


class Quran:
    '''
    Manage all Quran data, surah names, verses, and provide lookup functions.
    '''

    def __init__(self):
        '''
        Load Quran JSON from environment variable and organize by surah.
        '''
        quran_file = os.getenv("QURAN_FILE")

        with open(quran_file, "r", encoding="utf-8") as f:
            self.quran_data = json.load(f)

        self.surahs = self.organize_surahs()

    def organize_surahs(self):
        '''
        Convert raw ayah list into a dict of surahs for easy access.
        '''
        surahs = {}

        for aya in self.quran_data:

            sura_no = str(aya["sura_no"])

            if sura_no not in surahs:

                surahs[sura_no] = {
                    "name": aya["sura_name_ar"],        # Arabic name for display
                    "verses": []
                }

            surahs[sura_no]["verses"].append(aya["aya_text_emlaey"])

        return surahs

    def list_surahs(self):
        '''
        Show all surah names for user selection.
        '''
        print(Fore.YELLOW + "\nSurah List")

        for no, surah in self.surahs.items():

            print(f"{no}. {arabic(surah['name'])}")

    def show_surah(self, surah_no):
        '''
        Show all verses of a surah with proper Arabic reshaping.
        '''
        surah = self.surahs.get(str(surah_no))

        if not surah:

            print("Invalid surah number.")
            return

        print(f"\n{arabic('سورة')} {arabic(surah['name'])}")

        for i, verse in enumerate(surah["verses"], 1):

            print(Fore.GREEN + f"{i}. {arabic(verse)}")

    def get_surah_name(self, surah_no):
        '''
        Return Arabic surah name for any given surah number.
        '''
        surah = self.surahs.get(str(surah_no))

        if surah:
            return arabic(surah["name"])

        return "Unknown"