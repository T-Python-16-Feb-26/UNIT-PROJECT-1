import sys
import time
from datetime import datetime
from utils.colors import Color

def get_dynamic_greeting(name):
    
    hour = datetime.now().hour
    if 5 <= hour < 12:
        greet = "Good morning"
    elif 12 <= hour < 18:
        greet = "Good afternoon"
    else:
        greet = "Good evening"
    return f"{greet}, {name}! ✨"

def typewriter_effect(text, speed=0.04):
   
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def draw_colored_scale(value, low, high):
   
    width = 30

 
    if low == high:
        pos = 15

    elif value <= low:
        pos = int((value / low) * 10) if low != 0 else 0

    elif value <= high:
        pos = 10 + int(((value - low) / (high - low)) * 10)

    else:
     
        span = high - low if high != low else 1
        overshoot = min((value - high) / span, 1.0)
        pos = 21 + int(overshoot * 9)

    # نضمن أن pos يبقى داخل حدود المسطرة دائماً
    pos = max(0, min(pos, width))

    scale = ""
    for i in range(width + 1):
        if i == pos:
            scale += f"{Color.BOLD}{Color.WHITE}^{Color.RESET}"
        elif i < 10:
            scale += f"{Color.YELLOW}-{Color.RESET}"
        elif i <= 20:
            scale += f"{Color.GREEN}-{Color.RESET}"
        else:
            scale += f"{Color.RED}-{Color.RESET}"

   
    gap = max(1, 11 - len(str(low)))
    numbers = f"      {low}{' ' * gap}{high}"

    return f"  Low {Color.YELLOW}|{Color.RESET}{scale}{Color.RED}|{Color.RESET} High\n{numbers}"