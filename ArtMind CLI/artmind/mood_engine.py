import json
import os
import random
from typing import Tuple

BASE_DIR = os.path.dirname(__file__)
MODE_FILE = os.path.join(BASE_DIR, "modes.json")
SCENE_FILE = os.path.join(BASE_DIR, "scenes.json")



def load_json(file_name: str):
    try:
        with open(file_name, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"File loading error: {e}")
        return {}


def generate_scene() -> Tuple[str, str]:

    scenes = load_json(SCENE_FILE)

    if not scenes:
        print("Scenes file is empty or not found.")
        return "Idea Error", "Description Error"
        #عدد القيم الممكنه اللي راح تطلع لي هي 129600 قيمه مختلفه
    try:
        subject = random.choice(scenes.get("subjects", [" a character"]))
        location = random.choice(scenes.get("locations", [" a place"]))
        element = random.choice(scenes.get("elements", ["an object"]))
        lighting = random.choice(scenes.get("lighting_type", ["soft light"]))
        angle = random.choice(scenes.get("lighting_angle", ["side light"]))
        emotion = random.choice(scenes.get("emotion", ["a calm modd"]))

        if not all([subject, location, element, lighting, angle, emotion]):
            print("Scene data missing in scenes.json")
            return "Idea Error", "Description Error"

        idea = f"Draw {subject} in {location} next to {element}"
        description = f"with {lighting} lighting from {angle} showing {emotion}"

        return idea, description

    except Exception as e:
        print(f"Scene generation error: {e}")
        return "Idea Error", "Description Error"


def mood_palette(mood_type: str) -> str:

    moods = load_json(MODE_FILE)

    try:
        return moods["moods"].get(mood_type, "Default colors")
    except Exception:
        return "Default colors"


