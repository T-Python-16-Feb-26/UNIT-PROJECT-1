import os
import re
import time
from .reusable_things import *
from colorama import Fore, Style, init

init(autoreset=True)

#colors shortcut
Y  = Fore.YELLOW  + Style.BRIGHT
C  = Fore.CYAN    + Style.BRIGHT
R  = Fore.RED     + Style.BRIGHT
G  = Fore.GREEN   + Style.BRIGHT
M  = Fore.MAGENTA + Style.BRIGHT
W  = Style.BRIGHT
D  = Style.DIM
RS = Style.RESET_ALL

def _strip_ansi(text):
    return re.sub(r'\x1b\[[0-9;]*m', '', text)

def _box(lines, colour=Fore.WHITE, width=62):
    """Draw a box around a list of pre-formatted strings."""
    print(colour + "  ╭" + "─" * width + "╮" + RS)
    for line in lines:
        raw_len = len(_strip_ansi(line))
        pad = max(width - 2 - raw_len, 0)
        print(colour + "  │ " + RS + line + " " * pad + colour + " │" + RS)
    print(colour + "  ╰" + "─" * width + "╯" + RS)

TITLE_ART = r"""
  ████████╗██████╗ ██╗██╗   ██╗██╗  █████╗
     ██╔══╝██╔══██╗██║██║   ██║██║ ██╔══██╗
     ██║   ██████╔╝██║╚██╗ ██╔╝██║ ███████║
     ██║   ██╔══██╗██║ ╚████╔╝ ██║ ██╔══██║
     ██║   ██║  ██║██║  ╚██╔╝  ██║ ██║  ██║
     ╚═╝   ╚═╝  ╚═╝╚═╝   ╚═╝  ╚═╝ ╚═╝  ╚═╝
  ██████╗  ██████╗  ██████╗ ██╗     ██╗██╗  ██╗███████╗
  ██╔══██╗██╔═══██╗██╔════╝ ██║     ██║██║ ██╔╝██╔════╝
  ██████╔╝██║   ██║██║  ███╗██║     ██║█████╔╝ █████╗
  ██╔══██╗██║   ██║██║   ██║██║     ██║██╔═██╗ ██╔══╝
  ██║  ██║╚██████╔╝╚██████╔╝███████╗██║██║  ██╗███████╗
  ╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═╝╚══════╝
"""


# this prints the title 
def show_title():
    os.system("cls" if os.name == "nt" else "clear")
    print(Fore.YELLOW  + Style.BRIGHT + TITLE_ART + Style.RESET_ALL)
    peuse()
# this shows the intro

def show_intro(name):
    os.system("cls" if os.name == "nt" else "clear")
    print()
    lines = [
        D + "  The kingdom of Auraveil has fallen silent." + RS,
        "",
        D + "  Three nights ago, a creature of unimaginable power rose" + RS,
        D + "  from the depths of the Shattered Wastes. It tore through" + RS,
        D + "  the castle gates, scattered the royal guard like dust," + RS,
        D + "  and now nests in the ruins of what was once great." + RS,
        "",
        Y + "  👑  THE KING'S DECREE" + RS,
        Y + "  A GOLD MEDAL to whoever slays the beast." + RS,
        "",
        "  Every knight and mercenary has refused.",
        f"  But not you {RS}. {C}{name} ",
        "",
        D + "  You've always believed knowledge is the greatest weapon." + RS,
        D + "  Today you'll prove it." + RS,
        "",
    ]
    _box(lines, colour=Y, width=80)
    input(D + "\n  [ Press Enter to accept the quest... ]" + RS)


def show_quest_start():
    os.system("cls" if os.name == "nt" else "clear")
    print()
    lines = [
        D + "  Before you start your journey." + RS,
        "",
        D + "  the guards start explaining the map to you" + RS,
        D + "  on your way, there will be 3 different zones you must cross" + RS,
        D + "  between them at the crossroads you will meet wandering merchant" + RS,
        D + "  take that chance to buy items that will help you on your journey." + RS,
        "",
        R + "  Earn gold by killing monsters on you path" + RS,
        "",
        D + "  to prepare they recomend you visit the local shop before departure " + RS,
        
        "",
    ]
    _box(lines, colour=Y, width=80)
    peuse()
    

def show_location(location):
    os.system("cls" if os.name == "nt" else "clear")
    print(f"\n    {C} {location} \n")
    print(D + "  Shrouded in shadows. The path forward promises both risk and reward.\n"
              "  Do you venture in, or find another way around?.\n" + RS)

def show_crossroad():
    os.system("cls" if os.name == "nt" else "clear")
    print(f"\n  🔀  {C}Crossroads {RS}\n")
    print(D + "  The path splits. A travelling merchant has set up camp\n"
              "  nearby, their cart piled with curious items.\n" + RS)
    peuse()

def show_final_boss_intro(boss_name, boss_flavor, player_name):
    os.system("cls" if os.name == "nt" else "clear")
    print()
    time.sleep(0.3)
    lines = [
        f"  {R}THE FINAL MONSTER: {W}{boss_name}{RS}",
        "",
        f"  {D}{boss_flavor}{RS}",
        "",
        f"  To slay it, answer {W}3 questions correctly{RS}.",
        f"  Each correct answer drives your blade deeper.",
        f"  Use every item you have, {C}{player_name}{RS}.",
        f"  This is what you came for.",
        "",
    ]
    _box(lines, colour=R, width=100)
    input(D + "\n  [ Press Enter to face the monster... ]" + RS)



def show_victory(player):
    os.system("cls" if os.name == "nt" else "clear")
    lines = [
        f"  {Y}🏆  VICTORY!{RS}",
        "",
        D + "  The monster lets out one final earth-shaking roar and" + RS,
        D + "  collapses. The kingdom holds its breath — then erupts" + RS,
        D + "  in celebration." + RS,
        "",
        f"  {C}{player.name}{RS}, monster-slayer, rides home a legend.",
        f"  The King himself pins the gold medal to your chest.",
        "",
        f"  {Y}Gold: {player.gold} 🪙   |   Ending: ⭐⭐⭐ HERO OF THE REALM{RS}",
        "",
    ]
    _box(lines, colour=Y, width=80)


def show_partial_victory(player):
    os.system("cls" if os.name == "nt" else "clear")
    lines = [
        f"  {C}🗡  PARTIAL VICTORY{RS}",
        "",
        D + f"  You land 2 of 3 blows. Gravely wounded, the monster" + RS,
        D + "  tears itself free and flees into the wilderness." + RS,
        "",
        "  The kingdom is safe — for now. But the beast still lives.",
        f"  {C}{player.name}{RS} returns to a cautious welcome.",
        "",
        f"  {Y}Gold: {player.gold} 🪙   |   Ending: ⭐⭐ WOUNDED CHAMPION{RS}",
        "",
    ]
    _box(lines, colour=C, width=80)


def show_bad_ending(player):
    os.system("cls" if os.name == "nt" else "clear")
    lines = [
        f"  {R}💀  DEFEAT{RS}",
        "",
        D + f"  You land only one blow. The monster barely flinches." + RS,
        D + "  With a casual swipe it sends you flying into the mud." + RS,
        "",
        "  You crawl back to town, battered and empty-handed.",
        "  The King says nothing. The monster remains.",
        "",
        f"  {Y}Gold: {player.gold} 🪙   |   Ending: ⭐ THE FORGOTTEN{RS}",
        "",
    ]
    _box(lines, colour=R, width=80)


def show_defeat(player):
    os.system("cls" if os.name == "nt" else "clear")
    lines = [
        f"  {R}☠   GAME OVER{RS}",
        "",
        D + "  You fail to land a single blow. The monster devours" + RS,
        D + "  your courage, your knowledge, and your spirit whole." + RS,
        "",
        "  The kingdom mourns. Your name will not be remembered.",
        "",
        f"  {Y}Gold: {player.gold} 🪙   |   Ending: ☠  CONSUMED{RS}",
        "",
    ]
    _box(lines, colour=R, width=80)

    

    