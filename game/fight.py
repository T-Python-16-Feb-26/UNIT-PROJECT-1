from .question import *
from .effect import apply_item_effect
from .reusable_things import *

class Fight:
    def __init__(self, player):
        self.player = player
    # this diplay the question to the user
    def question_display(self, question):
        # this prints the answers
        print(f"{question['question']}")
        for i, answer in enumerate(question["choices"]):
            letter = chr(65 + i)
            print(f"{letter} - {answer}")



    def start(self):
        #here is the call to get the question
        question = Question().get_question(self.player)

        # this prints the answers
        self.question_display(question)

        while True:
            try:

                player_answer = input("choose the right answer (A-B-C-D), or I to access your inventory: ").strip().upper()
                

                if player_answer not in ["A","B","C","D","I"]:
                    raise ValueError
                

                if player_answer == "I":
                    clear_screen()
                    self.open_inventory(question)
                    self.question_display(question)

                    continue

                if player_answer == question["answer"]:
                    
                    print("Your answer is correct!")
                    self.player.win_score += 1
                    
                else:
                    print(f'Wrong answer. The correct answer is {question["answer"]}')
                
                break

            except ValueError:
                print("invalid input please answer with (A-B-C-D-I)")

    # this allow the user to use items to help with the question
    def open_inventory(self, question):
        if not self.player.inventory:
            clear_screen()
            print("your inventory is empty")
            
            return
        
        for i,item in enumerate(self.player.inventory):
            print(f"{i+1} - {item['name']} - {item['description']}")

        while True:
            try:
                item_use = input("Enter item number to use it or 9 to exit inventory: ")
                
                if item_use == "9":
                    clear_screen()
                    break

                item_use = int(item_use) - 1

                if item_use < 0:
                    print("invalid number")


                if item_use >= 0 and item_use < len(self.player.inventory):
                    clear_screen()
                    
                    item = self.player.inventory[item_use]
                    
                    apply_item_effect(self.player, question, item)

                    self.player.inventory.pop(item_use)
                    break
                else:
                    print("invalid number")
            except ValueError:
                print("please enter a valid number")
        


