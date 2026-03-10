import arabic_reshaper
from bidi.algorithm import get_display
from colorama import Fore

def arabic(text):
    '''
    Reshape Arabic text correctly for terminal display (RTL support).
    Needed in all outputs involving Arabic like surah names or verses.
    '''
    reshaped = arabic_reshaper.reshape(text)    # to shape Arabic letters
    return get_display(reshaped)                # to display right-to-left

def title(text):
    '''
    Print highlighted titles with color for better CLI UX.
    '''
    print(Fore.CYAN + "\n==============================")
    print(Fore.CYAN + text)
    print(Fore.CYAN + "==============================")