import json
import os

FILE = "learned_recipes.json"


def load_recipes():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)


def add_recipe(food, steps):
    data = load_recipes()
    data[food.lower()] = steps

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_learned_recipe(food):
    return load_recipes().get(food.lower())
