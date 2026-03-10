import json
import random

class Items():
    def __init__(self):
        with open("data/items.json", "r", encoding = "UTF-8") as f:
            data = json.load(f)
            self.items = data["items"]

    # this load 3 random items from the items json 
    def get_3_random_items(self, count=3):
        return random.sample(self.items, count)
