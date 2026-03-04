from .reusable_things import question_genre
from .player import player
from .shop import shop

class Game():
    def __init__(self):
        self.player = None
        self.game_over = False
        self.map = None

# game start
    def start(self):
        print("welcome to the game")
        input("press enter to start")
        self.character_creation()
        

    def character_creation(self):
        name = input("please enter your name: ")

        genre = self.genre_select()

        self.player = player(name, genre)

    def genre_select(self):
        while True:
            for i, genre in enumerate(question_genre):
                print(f" {i+1}- {genre}")

            genre_choice = input("pleae select a genre: ")
            if genre_choice in question_genre:
                print(f"you have selected {genre_choice}")
                break
            
            else:
                print("invalid choice, please try again")

# starting market
    def market(self):
        print(f"welcome to the market, you have {self.player.gold} gold")
        shop().start_shop(self.player)
        
        

        
