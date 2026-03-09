import json
import random

class World:
    def __init__(self, player):
        self.player = player
        with open("data/location.json", "r", encoding = "UTF-8") as f:
            data = json.load(f)
            self.data = data
# this gives a random location from the json
    def random_location(self):
        self.locations = random.choice(list(self.data.keys()))
        if self.locations == "boss":
            return self.random_location()
        
        return self.locations
# this gives a random monster from the location that has been taken before
    def random_monster(self):
        self.monster = random.choice(self.data[self.locations])
        return self.monster
    
    # this gives a random boss from the json
    def random_boss(self):
        self.boss = random.choice(self.data["boss"])
        return self.boss
    