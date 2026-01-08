import json
import os

FILE = "learned_foods.json"


def add_food(food):
    """
    Persistently add a new food label learned from user input
    """
    food = food.lower().strip()

    foods = []
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            foods = json.load(f)

    if food not in foods:
        foods.append(food)
        with open(FILE, "w") as f:
            json.dump(foods, f, indent=2)


def get_learned_foods():
    """
    Load all learned food labels (used by recognition module)
    """
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)
