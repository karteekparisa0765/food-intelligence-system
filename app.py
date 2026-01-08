import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import streamlit as st
from PIL import Image

from food_recognition import predict_food
from nutrition_db import get_nutrition
from recipe_db import get_recipe
from learned_foods import add_food
from learned_nutrition import add_nutrition
from learned_recipes import add_recipe

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Food Intelligence System",
    page_icon="🍽️",
    layout="centered",
)

# ---------------- SESSION STATE ----------------
st.session_state.setdefault("analyzed", False)
st.session_state.setdefault("food", None)
st.session_state.setdefault("confidence", None)
st.session_state.setdefault("nutrition", None)
st.session_state.setdefault("show_recipe", False)

# ---------------- HEADER ----------------
st.title("🍽️ Food Intelligence System")
st.caption("Multimodal Food Analysis • Nutrition • Recipes • Continuous Learning")

st.divider()

# ---------------- TABS ----------------
tab_image, tab_recipe = st.tabs(
    ["📷 Image-based Analysis", "📖 Recipe Finder (Text)"]
)

# ======================================================
# 🟢 TAB 1: IMAGE → NUTRITION + RECIPE
# ======================================================
with tab_image:
    st.subheader("Upload a food image")
    uploaded_file = st.file_uploader(
        "Supported formats: JPG, JPEG, PNG",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )

    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, width="stretch")

        col1, col2 = st.columns([1, 2])
        with col1:
            analyze_btn = st.button("🔍 Analyze Food", width="stretch")

        if analyze_btn and not st.session_state.analyzed:
            with st.spinner("Analyzing food image..."):
                food, confidence = predict_food(uploaded_file)
                nutrition = get_nutrition(food)

            st.session_state.food = food
            st.session_state.confidence = confidence
            st.session_state.nutrition = nutrition
            st.session_state.analyzed = True
            st.session_state.show_recipe = False

        # ---------------- RESULTS ----------------
        if st.session_state.analyzed:
            st.divider()
            st.subheader("🍴 Recognition Result")

            col_a, col_b = st.columns(2)
            col_a.metric("Food", st.session_state.food.capitalize())
            col_b.metric("Confidence", st.session_state.confidence)

            # -------- KNOWN FOOD --------
            if st.session_state.food != "Unknown Food":
                if st.session_state.nutrition:
                    st.subheader("🥗 Nutritional Information")

                    n1, n2, n3, n4 = st.columns(4)
                    n1.metric("Calories", st.session_state.nutrition["calories"])
                    n2.metric("Protein (g)", st.session_state.nutrition["protein"])
                    n3.metric("Fat (g)", st.session_state.nutrition["fat"])
                    n4.metric("Carbs (g)", st.session_state.nutrition["carbs"])

                st.subheader("📖 Recipe")

                if st.button("Show Recipe"):
                    st.session_state.show_recipe = True

                if st.session_state.show_recipe:
                    recipe = get_recipe(st.session_state.food)
                    if recipe:
                        for i, step in enumerate(recipe, 1):
                            st.markdown(f"**{i}.** {step}")
                    else:
                        st.info("Recipe not available yet.")

            # -------- UNKNOWN FOOD → LEARN --------
            else:
                st.warning("This food is unknown. Help the system learn.")

                with st.expander("🧠 Teach the System", expanded=True):
                    with st.form("learn_from_image"):
                        food_name = st.text_input("Food name")

                        col_n1, col_n2 = st.columns(2)
                        with col_n1:
                            calories = st.number_input("Calories (kcal)", min_value=0)
                            protein = st.number_input("Protein (g)", min_value=0.0)
                        with col_n2:
                            fat = st.number_input("Fat (g)", min_value=0.0)
                            carbs = st.number_input("Carbohydrates (g)", min_value=0.0)

                        recipe_text = st.text_area(
                            "Recipe steps (one per line)",
                            height=160,
                        )

                        submit = st.form_submit_button("💾 Save & Learn")

                    if submit:
                        add_food(food_name)
                        add_nutrition(food_name, calories, protein, fat, carbs)

                        if recipe_text.strip():
                            steps = [
                                s.strip()
                                for s in recipe_text.split("\n")
                                if s.strip()
                            ]
                            add_recipe(food_name, steps)

                        st.success("Food knowledge learned successfully!")
                        st.session_state.analyzed = False
                        st.rerun()

# ======================================================
# 🔵 TAB 2: TEXT → RECIPE ONLY
# ======================================================
with tab_recipe:
    st.subheader("Search recipe by food name")

    food_query = st.text_input(
        "Enter food name",
        placeholder="e.g., pizza, dosa, chicken biryani",
    )

    if st.button("🔎 Get Recipe"):
        recipe = get_recipe(food_query)

        if recipe:
            st.success("Recipe found!")
            for i, step in enumerate(recipe, 1):
                st.markdown(f"**{i}.** {step}")
        else:
            st.warning("Recipe not found. Teach the system.")

            with st.expander("🧠 Add New Recipe", expanded=True):
                with st.form("learn_recipe_text"):
                    recipe_text = st.text_area(
                        "Recipe steps (one per line)",
                        height=180,
                    )
                    submit = st.form_submit_button("💾 Save Recipe")

                if submit:
                    steps = [
                        s.strip()
                        for s in recipe_text.split("\n")
                        if s.strip()
                    ]
                    add_recipe(food_query, steps)
                    st.success("Recipe learned successfully!")
                    st.rerun()
