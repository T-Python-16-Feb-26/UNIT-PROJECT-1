import os

QUESTION_GENRE = {
    "general": "general",
    "history": "History",
    "math": "Math"
}


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def peuse():
    input("press enter to continue")