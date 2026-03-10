from .reusable_things import *
from .player import Player
from .shop import Shop
from .world import *
from .question import *
from .fight import Fight

class Game():
    def __init__(self):
        self.player = None
        self.world = None

# game start
    def start(self):
        clear_screen()

        print("welcome to the game")
        peuse()
        self.character_creation()
        self.market()
        self.questions_loop()
        self.boss_fight()
        
# creating a character with a name and saving the genre
    def character_creation(self):
        clear_screen()
        while True:
            name = input("please enter your name: ").strip()
            if not name:
                print("Name can not be empty. Please enter a valid name ")
                continue
            if len(name) > 15:
                print("Name cant be more then 15 character ")
                continue
            break

        genre = self.genre_select()

        self.player = Player(name, genre)

# this is to selecet the question genre
    def genre_select(self) -> str:
        clear_screen()

        for i, genre in enumerate(QUESTION_GENRE):
                print(f" {i+1}- {genre}")
        #this here keep asking the user to choose a genre by number
        while True:

            genre_choice = input("pleae select a genre using it number: ")
            if genre_choice.isdigit():
                genre_index = int(genre_choice) - 1

                if genre_index >= 0 and genre_index < len(QUESTION_GENRE):
                    genre_selected = QUESTION_GENRE[genre_index]
                    print(f"you have selected {genre_selected}")
                    return genre_selected
                
                else:
                    print("invalid choice, please try again")
            else:
                print("please enter a number")

# starting market
    def market(self):
        clear_screen()
        print(f"you have {self.player.gold} gold")
        # this asks the user to choose if they want to shop for items or no
        while True:
            enter_shop =input("would you like to go inside the shop? (y/n): ")
            if enter_shop.lower() == "y":
                Shop().start_shop(self.player)
                break
            elif enter_shop.lower() == "n":
                print("you walk away")
                break
            else :
                print("invalid input, please enter y or n")
            
       
# starting the loop (goes 3 times in a row)
    def questions_loop(self):
        self.world = World(self.player)
       
        while self.player.question_round < 3:
            clear_screen()
            location = self.world.random_location()
            monster = self.world.random_monster()


            # this is to ask the user choice to skip the question and the reward 
            # or take the question 
            print(f"on your way you see a {location}, the risk of going in might outwaight the reword")
            while True:
                skip_location = input("do you got in or try to find another way around (y/n): ")
                if skip_location.lower() == "y":
                    print(f"you enter a {location}")
                    peuse()
                    print(f"{monster['flavor']}")
                    print(f"a {monster['name']} appears!!")
                    print("to defeat the monster you have to answer his question")
                    peuse()
                    current_win_score = self.player.win_score
                    Fight(self.player).start()
                    if current_win_score < self.player.win_score:
                        print("You gain 2 gold!")
                        self.player.gold += 2
                    peuse()

                    clear_screen()
                    break
                    
                    
                elif skip_location.lower() == "n":
                    print(f"after some time you found a way around the {location}")
                    break
                else:
                    print("invalid input, please enter y or n")

            print("on the crossroad you found a shop")
            self.market()

            self.player.question_round += 1


    # this is the function for the boss fight
    def boss_fight(self):
        clear_screen()
        boss = self.world.random_boss()
        print("at the end of your quest you arrive at the castle of the fiend you must destroy")
        print("entring the castle you see it before you")
        print(boss["name"])
        print(boss["flavor"])
        print("you must answer three questions, the number of correct answers will count to the your ending")
        peuse()
        clear_screen()
        # this is to track the user correct answers
        current_win_score = self.player.win_score
        #this diplays the question of the boss 3 times in a row
        for i in range(3):

            Fight(self.player).start()
            
# this check the user answers count then display an ending 
        ending = self.player.win_score - current_win_score

        if ending == 3:
            print("You were able to kill the fiend and return to the kingdom with its head.")
            print("After collecting the reward, you are celebrated as a hero and the kingdom lives in peace ever after.")
            print("Happy ending!!")

        elif ending == 2:
            print("You were able to kill the fiend, but you couldn't collect the proof.")
            print("Returning to the kingdom without the reward, you feel at peace knowing the monster will never attack the people again.")
            print("Good ending!!")

        elif ending == 1:
            print("With your last breath, you strike the fiend with a powerful blow.")
            print("You lie beside the fiend's corpse, waiting for the light to fade from your eyes.")
            print("Your final thought is that no one will ever know the good you did, but at least they will live another day.")
            print("Bad ending!!")

        elif ending == 0:
            print("You never knew how strong the fiend truly was, yet you tried to fight it.")
            print("The creature quickly shows you how weak and small human strength is compared to its power.")
            print("Disappointed, the fiend strikes you down where you stand, leaving nothing behind to recognize.")
            print("You are forgotten by history, and soon the people of the kingdom will face the same fate.")
            print("Worst ending!!")

        
        
        print("Thank you for playing.")

        peuse()
        

        
        

        
        

        
