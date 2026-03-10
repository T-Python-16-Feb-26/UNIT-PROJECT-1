from .reusable_things import *

from .items import Items

class Shop():
    def __init__(self):
        self.items = Items()
# this display items for the user to buy then store it in user inventory
    def start_shop(self, player):

        print("welcome to the shop")

        items = self.items.get_3_random_items()

        for i, item in enumerate(items, 1):
            print(f"{i} - {item['name']} - {item['description']} - price: {item['price']} gold")


        # input validation
        while True:
            buy_choice = input("please select an item to buy (1-3) or 0 to exit the shop: ").strip()

            if not buy_choice.isdigit():
                print("invalid input, please enter a number")
                continue
            buy_choice = int(buy_choice)
            
            if buy_choice < 0 or buy_choice > 3:
                print("invalid number, please enter a number between 0 and 3")
                continue
            break

        if buy_choice == 0:
            print("exiting the shop")
            return
        
        buy_choice -= 1
        if player.gold >= items[buy_choice]['price']:
            player.spend_gold(items[buy_choice]['price'])
            player.inventory.append(items[buy_choice])
            print(f"{items[buy_choice]['name']} had been added to your inventory")
        else:
            print("You don't have enough gold to buy this item")

        # this display the inventory for the user
        print(f"your gold: {player.gold}")
        print("your inventory: ")
        for i,item in enumerate(player.inventory):
            print(f"{i+1} - {item['name']} - {item['description']}")
        peuse()

    