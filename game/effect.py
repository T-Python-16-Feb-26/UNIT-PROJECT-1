import random

# this is used for Scroll of Wisdom/Book of Wisdom items
def remove_option(player, question, value):
    correct = question["answer"]
    letters = ["A","B","C","D"]

    wrong_index = [i for i, letter in enumerate(letters)
                   if letter != correct]
    
    remove_index = random.sample(wrong_index, value)

    for index in remove_index:
        question["choices"][index] = "---removed---"

    print("a wrong answer has been removed")

# this is used for Golden Coin item
def give_gold(player, question, value):
    player.add_gold(value)
    print(f"you gaind {value} gold")
# this is used for Oracle's Whisper item
def give_hint(player, question, value):
    print(f"this is the hint: {question['hint']}")



EFFECT = {
    "remove_option": remove_option,
    "give_gold": give_gold,
    "give_hint": give_hint
}

def apply_item_effect(player, question, item):
    effect = item["effect"]
    effect_type = effect["type"]
    value = effect["value"]

    effect_function = EFFECT.get(effect_type)

    if effect_function:
        effect_function(player, question, value)
    else:
        print("effect is unknown")

