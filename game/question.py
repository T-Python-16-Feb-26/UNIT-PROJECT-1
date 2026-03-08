import random
import json



class Question():
    def __init__(self):
        with open("data/question.json", "r", encoding = "UTF-8") as f:
            data = json.load(f)
            self.question = data

# this takes questions with the same genre the pleyer choose then store it in a list and return 1 of them at random
    def get_question(self, player):
        for q in self.question:
            if q["genre"] == player.genre and q not in player.question_list:
                player.question_list.append(q)
        

        return random.choice(player.question_list)