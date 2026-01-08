import json
import os

FILE = "learned_nutrition.json"

def load_nutrition():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

def add_nutrition(food, calories, protein, fat, carbs):
    data = load_nutrition()
    data[food.lower()] = {
        "calories": calories,
        "protein": protein,
        "fat": fat,
        "carbs": carbs
    }
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_learned_nutrition(food):
    return load_nutrition().get(food.lower())
