# 🍛 Smart Indian Recipe Recommender

An interactive recipe discovery application that allows users to:
- Search Indian recipes by **ingredients**
- Search recipes by **recipe name**
- Learn cooking through **top-ranked YouTube videos**

---

## 🔍 Features

- Ingredient-based recipe recommendation
- Recipe name fuzzy search (word-order independent)
- Ingredient rarity & importance weighting
- YouTube Data API integration
- Top 3 cooking videos ranked by views & likes
- Beginner-friendly UI using Streamlit

---

## 🧠 How It Works

1. Recipes are ranked using:
   - Ingredient overlap
   - Rare ingredient prioritization
   - User ingredient coverage
2. Cooking instructions are fetched from YouTube instead of hardcoding steps
3. Videos are ranked using a weighted popularity score (views + likes)

---

## 🛠️ Tech Stack

- Python
- Pandas
- Streamlit
- YouTube Data API v3
- Kaggle Indian Food 101 dataset

---

## ▶️ How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py



