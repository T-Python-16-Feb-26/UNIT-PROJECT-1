this is just my coding journal to keep taps on what i was doing and my prograss with the project

======================================================================== 03/03 
__________the idea of the game__________

the player start with entering his name then 4 genre of of questions like 
"history, math, entertainment, famous people " 
    after that we show the player a small interdiction for the game 
    and the story tells of a monster that attacked the castle and of the king putting a reword 
    for its head and you the player took the task of slaying the monster, 
        you start with 3 gold and a choice to enter the market of starting the journey, 
            if he goes to the market he gets to buy one item out of three or save his gold for later, 
        after that he has to start the journey where his first stop would be at :
        a swamp or a cave or a forest (the program will pick random for every run one of those)
        where he has a choice to enter or skip, 
            if enter he will face a monster (a question from one of the three genres he choose at the start ) if answer correct he gets gold and move to the next crossroads,
                where he will have a choice to meet the shop keeper and buy more items, 
        this cycle will repeat 3 times then he will face the final monster where he will have to answer 3 question correctly every correct answer will raise the chance of killing the monster and winning the game, 
            here the questions will be from all the genres and he will have to use all the items he can to win


__________core design pattern__________

Game Engine
Player
Question System
Item System
Map / Path System
Shop System
Combat System

---folder structure

    trivia_roguelike/
    │
    ├── main.py
    ├── game/
    │   ├── engine.py
    │   ├── player.py
    │   ├── world.py
    │   ├── combat.py
    │   ├── shop.py
    │   ├── items.py
    │   └── questions.py
    │
    ├── data/
    │   ├── questions.json
    │   ├── items.json
    │   └── monsters.json


======================================================================== 03/04 

main.py
    only has the game class called then executed

game.py
    class game init with player(name,gold,game state,map)
    methods:
        start method printing the welcome then calling the charecter creator method
        charecter creator method askes for name then call for selected genre method
        selected genre method list all genre from "reusables file" then takes user input
since im using a lot a files and there is information i need to reuse over and over again i will make a file called "reusables_things" that contain them so i can call them from anywhere (no idea how would that work tbh)
        i made the player file host those 2 values the name and genre
        the market method call the shop class which load the items from the items class that load it from the json in the data folder

======================================================================== 03/05 
added the world file where it will load a random location then a random monster from the json file
        a method in the logic that calls the random location then a random monster and store it for later use
add the location.json that stores the locations and the monsters inside these locations
======================================================================== 03/08
changes on the logic file and the questions_loop method, added player choices like the choice to take the question or not and also the market method called right after to goive the player the ability to spend the money the won after the question
added a json file with the questions and now i will start working on the questions filter (gonnna be the hardest part of the code T-T)
added the get random question metthod in the question file then called it on the logic file 
need to work on the users answering the questions and how it works with other player attrebutes
======================================================================== 03/09
panic kicked in its 6AM need to finish
questions loop
how items works with questions
boss fight
endings
make it all look good 
    done with the question loop and items and eveything else now all i need to make is the boss fight-endings-work a bit on the style
for the boss fight i want to reuse the function in fight but i already put there if the user has the correct answer it adds gold, which is not that useful in the boss fight since we wont visit the shop again
insted i will replace the money modifire with a value stored in player, if it increased it will add gold in the mid-game
if it increased in the boss fight it will add to the ending modifire
done with boss and endings now working on validating user input

