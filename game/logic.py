from .reusable_things import *
from .player import player
from .shop import shop
from world import *

class Game():
    def __init__(self):
        self.player = None
        self.game_over = False
        self.map = None

# game start
    def start(self):
        clear_screen()

        print("welcome to the game")
        peuse()
        self.character_creation()
        self.market()
        self.questions_loop()
        

    def character_creation(self):
        clear_screen()

        name = input("please enter your name: ")

        genre = self.genre_select()

        self.player = player(name, genre)


    def genre_select(self):
        clear_screen()

        for i, genre in enumerate(QUESTION_GENRE):
                print(f" {i+1}- {genre}")

        while True:

            genre_choice = input("pleae select a genre: ")
            if genre_choice in QUESTION_GENRE:
                print(f"you have selected {genre_choice}")
                break
            
            else:
                print("invalid choice, please try again")

# starting market
    def market(self):
        clear_screen()
        print(f"you have {self.player.gold} gold")
        shop().start_shop(self.player)
       
# starting the loop (goes 3 times in a row)
    def questions_loop(self):
        while self.question_round <= 3:
            clear_screen()
            location = self.random_location()
            monster = self.random_monster()






            self.question_round += 1
        
        

        
