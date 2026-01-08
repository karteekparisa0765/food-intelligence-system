# Structured nutrition database (white-box knowledge)

from learned_nutrition import get_learned_nutrition

NUTRITION_DB = {
    "pizza": {"calories": 285, "protein": 12, "fat": 10, "carbs": 36},
    "burger": {"calories": 295, "protein": 17, "fat": 14, "carbs": 30},
    "salad": {"calories": 150, "protein": 5, "fat": 7, "carbs": 18},
    "idli": {"calories": 58, "protein": 2, "fat": 0.4, "carbs": 12},
    "dosa": {"calories": 168, "protein": 4, "fat": 6, "carbs": 25},
}


def get_nutrition(food_name):
    """
    Retrieve nutrition from static DB first,
    then fallback to learned nutrition.
    """
    food_name = food_name.lower().strip()

    # 1️⃣ Static white-box nutrition
    if food_name in NUTRITION_DB:
        return NUTRITION_DB[food_name]

    # 2️⃣ Learned nutrition (ASEv memory)
    return get_learned_nutrition(food_name)
