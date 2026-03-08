import os

QUESTION_GENRE = [
    "history",
    "math",
    "entertainment",
    "famous people",
    "science",
    "geography"
]


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def peuse():
    input("press enter to continue")