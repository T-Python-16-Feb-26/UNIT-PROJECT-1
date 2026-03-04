from .items import Items

class shop():
    def __init__(self):
        self.items = Items()

    def start_shop(self, player):

        print("welcome to the shop")

        items = self.items.get_3_random_items()

        for i, item in enumerate(items, 1):
            print(f"{i} - {item['name']} - {item['description']} - price: {item['price']} gold")

        buy_choice = input("please select an item to buy (1-3) or 0 to exit the shop: ")
        if buy_choice == 0:
            print("exiting the shop")
            return
        
        buy_choice = int(buy_choice) -1
        if player.gold >= items[buy_choice]['price']:
            player.gold -= items[buy_choice]['price']
            player.inventory.append(items[buy_choice])
            print(f"{items[buy_choice]['name']} had been added to your inventory")
        else:
            print("you dont have enough gold to buy this item")

    