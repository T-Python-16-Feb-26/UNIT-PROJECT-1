import time
from colorama import Fore, Style

def notification_box (title:str, message:str, color:str = "white") -> None:

 """ colors = {
        "green" :Fore.GREEN,
        "yellow": Fore.YELLOW,
        "blue": Fore.BLUE,
        "white": Fore.WHITE
    }

    chosen_color = colors.get(color.lower(), Fore.WHITE)
    width = max(len(title), len(message))

    print(chosen_color + "="*width)
    print(f"{title.center(width)}")
    print("-" *width + Style.RESET_ALL)
    time.sleep(1)
def success(message :str) -> None: 
        notification_box("SUCCESS", message, "green")
    
def error(message:str) ->None:
        notification_box("Error", message, "red")
    
def warning(message:str) ->None:
        notification_box("WARNING", message , "yellow")
       """
def new_level(message:str) -> None:
        notification_box("LEVEL UP!",
        f"You have been promoted to {new_level}", "blue")
    
def session_end()->None:
        notification_box("SESSION COMPLETE!",
        "Time is up! Please evaluate your drawing!", "yellow")
        