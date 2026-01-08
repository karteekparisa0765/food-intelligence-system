# recipe_db.py
# White-box + learned recipe knowledge base

from learned_recipes import get_learned_recipe

RECIPE_DB = {
    "pizza": [
        "Prepare pizza dough",
        "Spread tomato sauce",
        "Add cheese and toppings",
        "Bake at 220°C for 12–15 minutes",
    ],
    "burger": [
        "Prepare burger patty",
        "Toast burger buns",
        "Assemble patty, veggies, and sauce",
        "Serve hot",
    ],
    "idli": [
        "Soak rice and urad dal",
        "Grind into batter and ferment",
        "Steam batter in idli moulds",
        "Serve with chutney",
    ],
    "dosa": [
        "Prepare fermented dosa batter",
        "Spread batter on hot pan",
        "Cook until crisp",
        "Serve with sambar",
    ],
}


def get_recipe(food_name):
    """
    Returns recipe from:
    1️⃣ Learned recipes (ASEv memory)
    2️⃣ Static white-box recipe DB
    """
    # 1️⃣ Learned recipe
    learned = get_learned_recipe(food_name)
    if learned:
        return learned

    # 2️⃣ Static recipe
    return RECIPE_DB.get(food_name.lower())
