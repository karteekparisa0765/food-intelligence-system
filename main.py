import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from food_recognition import predict_food
from nutrition_db import get_nutrition
from learned_foods import add_food
from learned_nutrition import add_nutrition


def generate_report(image_path):
    food, confidence = predict_food(image_path)

    print("\n--- Nutrition Report (Data-to-Product Output) ---")
    print(f"Recognized Food : {food}")
    print(f"Model Confidence: {confidence}")

    # ----------------------------
    # Case 1: Unknown food → learn
    # ----------------------------
    if food == "Unknown Food":
        print("\nFood not recognized. Teaching required.")

        food_name = input("Enter food name: ").strip().lower()

        calories = int(input("Calories (kcal): "))
        protein = float(input("Protein (g): "))
        fat = float(input("Fat (g): "))
        carbs = float(input("Carbohydrates (g): "))

        add_food(food_name)
        add_nutrition(food_name, calories, protein, fat, carbs)

        print("\nFood learned successfully.")
        print("Run the program again to see recognition.")
        return

    # ----------------------------
    # Case 2: Known food
    # ----------------------------
    nutrition = get_nutrition(food)

    if nutrition:
        print(f"Calories (kcal) : {nutrition.get('calories')}")
        print(f"Protein (g)     : {nutrition.get('protein')}")
        print(f"Fat (g)         : {nutrition.get('fat')}")
        print(f"Carbs (g)       : {nutrition.get('carbs')}")
    else:
        print("Nutrition data not available yet.")


if __name__ == "__main__":
    generate_report("sample_food.jpg")
