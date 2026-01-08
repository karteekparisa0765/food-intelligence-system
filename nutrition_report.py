def generate_nutrition_report(food, confidence, nutrition):
    """
    Converts predictions into a user-facing PRODUCT
    """

    report = {
        "Recognized Food": food,
        "Model Confidence": confidence,
    }

    # Case 1: Nutrition is available
    if nutrition is not None:
        report.update(
            {
                "Calories (kcal)": nutrition.get("calories", "N/A"),
                "Protein (g)": nutrition.get("protein", "N/A"),
                "Fat (g)": nutrition.get("fat", "N/A"),
                "Carbohydrates (g)": nutrition.get("carbs", "N/A"),
                "Health Note": health_note(nutrition),
            }
        )

    # Case 2: Nutrition not available
    else:
        report.update(
            {
                "Nutrition Status": "Not available",
                "Health Note": "Nutrition data not available for this food yet.",
            }
        )

    return report


def health_note(nutrition):
    """
    Simple rule-based health reasoning (white-box)
    """
    calories = nutrition.get("calories")

    if calories is None:
        return "Health impact cannot be determined yet."

    if calories > 250:
        return "High calorie food. Consume in moderation."
    else:
        return "Light food. Suitable for frequent consumption."
