Adventure Quiz Game

Overview
--------
This is a CLI-based adventure game where the player explores a world filled with monsters, shops, and challenges. The game combines trivia questions with a turn-based adventure. The player creates a character, chooses a genre of questions, and navigates through different locations to defeat monsters and eventually face a boss. Players can collect items, gain gold, and make strategic choices that affect the outcome of the game.

Features & User Stories
----------------------
As a player, I should be able to:

- Create a character with a name and select a question genre.
- Navigate through different locations in the game world.
- Encounter monsters and answer genre-based trivia questions to defeat them.
- Skip or engage in risky locations.
- Collect gold and items by answering questions correctly.
- Access an inventory to use items like hints, gold boosters, or to remove wrong answers.
- Visit shops to buy items with gold.
- Face a final boss and answer multiple questions to determine the ending.
- Experience multiple endings based on performance in the boss fight.
- Pause and read prompts with clear CLI interface enhanced by colored text for better immersion.

Usage
-----
After cloning the project, you can start the game in your terminal:

python main.py

Gameplay Commands / Choices:

- Character Creation:
  - Type your character name (max 15 characters).
  - Select your question genre by entering the number corresponding to your choice.

- Exploring Locations:
  - When a location appears, choose:
    - 'y' → Enter the location and face the monster/question.
    - 'n' → Avoid the location and continue your journey.

- Answering Questions:
  - Choose an answer by typing 'A', 'B', 'C', or 'D'.
  - Type 'I' to open your inventory and use items before answering.

- Inventory Management:
  - When in the inventory, type the item number to use it.
  - Type '9' to exit the inventory.

- Shopping:
  - Type the item number to purchase an item from the shop.
  - Type '0' to exit the shop.

- Boss Fight:
  - Answer three questions to defeat the final boss.
  - The number of correct answers affects the ending of your adventure.

Additional Notes
----------------
- The game uses Python 3 with the following libraries:
  - colorama → For colorful CLI output.
  - rich → Optional for enhanced text formatting.
- Data for locations, monsters, questions, and items are stored in JSON files under the 'data/' directory.
- The game is fully text-based, and all interactions occur via the CLI.

