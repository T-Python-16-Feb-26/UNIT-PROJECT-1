

class Player():
    def __init__(self, name, genre):
        self.name = name
        self._gold = 3
        self.genre = genre
        self.inventory = []
        self.question_round = 0
        self.question_list = []
        self.win_score = 0

    @property
    def gold(self) -> int:
        return self._gold
    
    def add_gold(self, amount:int) -> None:
        self._gold += amount

    def spend_gold(self,amount:int) -> bool:
        if self._gold >= amount:
            self._gold -= amount
            return True
        return False

