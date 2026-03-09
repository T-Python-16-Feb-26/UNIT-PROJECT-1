

class Player():
    def __init__(self, name, genre):
        self.name = name
        self.gold = 3
        self.genre = genre
        self.inventory = []
        self.question_round = 0
        self.question_list = []
        self.win_score = 0