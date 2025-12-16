import streamlit as st
import pandas as pd
from collections import Counter
from youtube_fetcher import get_top_recipe_videos

# ----------------------------------
# CONFIG
# ----------------------------------
YOUTUBE_API_KEY = "AIzaSyC3iN-sZTwyo30G-BbU0eB34MSio-ZM7zU"

st.set_page_config(
    page_title="Smart Indian Recipe Recommender",
    page_icon="🍛",
    layout="centered"
)

st.title("🍛 Smart Indian Recipe Recommender")
st.write("Search recipes by ingredients OR by recipe name.")

# ----------------------------------
# LOAD DATA
# ----------------------------------
df = pd.read_csv("archive/indian_food.csv")

# Ingredients preprocessing
df["ingredients_list"] = (
    df["ingredients"]
    .str.lower()
    .str.split(", ")
)

# Name preprocessing (IMPORTANT FIX)
df["name_clean"] = (
    df["name"]
    .str.lower()
    .str.replace(r"[^a-z\s]", "", regex=True)
)

# ----------------------------------
# INGREDIENT RARITY + WEIGHTS
# ----------------------------------
all_ingredients = [i for sub in df["ingredients_list"] for i in sub]

freq = Counter(all_ingredients)
rarity = {k: 1 / v for k, v in freq.items()}

IMPORTANT = ["aloo", "paneer", "palak", "chicken", "rice", "dal"]
COMMON = ["salt", "oil", "water"]

def ingredient_weight(i):
    if i in IMPORTANT:
        return 2.0
    if i in COMMON:
        return 0.2
    return 1.0

def calculate_score(recipe_ing, user_ing):
    matched = set(recipe_ing) & set(user_ing)
    if not matched:
        return 0

    weighted_match = sum(
        ingredient_weight(i) * rarity.get(i, 1)
        for i in matched
    )

    user_coverage = len(matched) / len(user_ing)
    recipe_penalty = len(recipe_ing)

    return (0.6 * weighted_match / recipe_penalty) + (0.4 * user_coverage)

# ----------------------------------
# SMART RECIPE NAME SEARCH (FIX)
# ----------------------------------
def search_recipes_by_name(df, query):
    query_words = set(query.lower().split())

    def match_score(name_clean):
        name_words = set(name_clean.split())
        return len(query_words & name_words)

    temp = df.copy()
    temp["name_match_score"] = temp["name_clean"].apply(match_score)

    results = (
        temp[temp["name_match_score"] > 0]
        .sort_values("name_match_score", ascending=False)
    )

    return results

# ----------------------------------
# UI MODE SELECTION
# ----------------------------------
mode = st.radio(
    "Choose how you want to search:",
    ["Search by Ingredients", "Search by Recipe Name"]
)

# ======================================================
# MODE 1: SEARCH BY INGREDIENTS
# ======================================================
if mode == "Search by Ingredients":

    ingredient_options = sorted(set(all_ingredients))

    user_ingredients = st.multiselect(
        "Select ingredients you have:",
        ingredient_options
    )

    top_n = st.slider("Number of recipes", 1, 5, 3)

    if st.button("Find Recipes"):
        if not user_ingredients:
            st.warning("Please select at least one ingredient.")
        else:
            df["score"] = df["ingredients_list"].apply(
                lambda x: calculate_score(x, user_ingredients)
            )

            results = (
                df[df["score"] > 0]
                .sort_values("score", ascending=False)
                .head(top_n)
            )

            for _, row in results.iterrows():

                st.markdown(f"## 🍽️ {row['name']}")
                st.write("**Ingredients:**", row["ingredients"])

                missing = set(row["ingredients_list"]) - set(user_ingredients)
                st.write(
                    f"❌ Missing: {', '.join(missing) if missing else 'None'}"
                )

                st.subheader("📺 Top Cooking Videos")
                videos = get_top_recipe_videos(
                    row["name"], YOUTUBE_API_KEY, 3
                )

                for v in videos:
                    st.write(
                        f"**{v['title']}**  \n"
                        f"Channel: {v['channel']} | "
                        f"Views: {v['views']:,} | Likes: {v['likes']:,}"
                    )
                    st.video(
                        f"https://www.youtube.com/watch?v={v['video_id']}"
                    )

                st.write("---")

# ======================================================
# MODE 2: SEARCH BY RECIPE NAME (FIXED)
# ======================================================
if mode == "Search by Recipe Name":

    query = st.text_input("Enter recipe name (e.g. Aloo Palak)")

    if query:
        results = search_recipes_by_name(df, query)

        if results.empty:
            st.warning("No recipe found.")
        else:
            dish = st.selectbox(
                "Select a recipe:",
                results["name"].tolist()
            )

            recipe = results[results["name"] == dish].iloc[0]

            st.markdown(f"## 🍛 {recipe['name']}")
            st.write("**Ingredients:**", recipe["ingredients"])

            st.subheader("📺 Top Cooking Videos")
            videos = get_top_recipe_videos(
                recipe["name"], YOUTUBE_API_KEY, 3
            )

            for v in videos:
                st.write(
                    f"**{v['title']}**  \n"
                    f"Channel: {v['channel']} | "
                    f"Views: {v['views']:,} | Likes: {v['likes']:,}"
                )
                st.video(
                    f"https://www.youtube.com/watch?v={v['video_id']}"
                )
