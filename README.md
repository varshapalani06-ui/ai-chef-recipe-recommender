# 👨‍🍳 AI Chef — Ingredient-Priority Recipe Recommendation System

A clean, explainable **Ingredient-Priority Recipe Recommendation** web application built with **Python**, **Streamlit**, and **MongoDB** (via **PyMongo**).

Instead of naive keyword matching or simply counting ingredients, the recommendation engine weighs each ingredient based on its culinary importance (e.g., proteins and main items like *Chicken=10*, *Paneer=9* carry significantly higher weight than pantry staples like *Garlic=2* or *Salt=1*).

---

## 🌟 Key Features

- **Ingredient Selection**: Search and select from 35+ common Indian and international ingredients grouped by category (Main Proteins, Vegetables & Staples, Aromatics & Spices, Pantry Basics).
- **Priority-Weighted Scoring Algorithm**:
  - Main ingredients have a stronger effect on recipe ranking.
  - Balances weighted priority score with recipe completeness match percentage.
  - Normalized across different recipe ingredient counts for fair ranking.
- **Explainable Matching**: Shows matched ingredients ("You Have"), missing ingredients ("You Need"), priority score, and match percentage for every recipe card.
- **Detailed Recipe View**: Step-by-step instructions, ingredients breakdown, preparation time, difficulty level, and category.
- **MongoDB-Backed**: All ingredients, priorities, and recipes are stored in and queried directly from MongoDB.
- **Graceful Error Handling**: Resilient to database connection failures, missing inputs, and empty search results.

---

## 🗂️ Project Structure

```
ingredient-recipe-app/
│
├── app.py              # Streamlit UI application
├── database.py         # MongoDB connection & PyMongo query functions
├── recommendation.py   # Ingredient-priority scoring & ranking algorithm
├── seed.py             # Database seed script (36 ingredients + 20 recipes)
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Git ignore rules
└── README.md           # Documentation
```

---

## 📊 Recommendation Algorithm

The scoring formula calculates two key metrics for each recipe in MongoDB:

1. **Weighted Priority Score**:
   $$\text{Priority Score} = \left(\frac{\sum \text{Priority of Matched Ingredients}}{\sum \text{Priority of All Recipe Ingredients}}\right) \times 100$$

2. **Match Percentage**:
   $$\text{Match Percentage} = \left(\frac{\text{Count of Matched Ingredients}}{\text{Total Recipe Ingredients}}\right) \times 100$$

3. **Combined Final Score**:
   $$\text{Final Score} = (0.60 \times \text{Priority Score}) + (0.40 \times \text{Match Percentage})$$

### Why this works:
If a user selects `Chicken + Onion + Garlic`:
- **Recipe A (Chicken Fried Rice)**: Matches `Chicken (10)` + `Onion (5)` + `Garlic (2)` = **Score: 27.3%**
- **Recipe B (Fish Fry)**: Matches `Onion (5)` + `Garlic (2)` = **Score: 20.0%**

Recipe A ranks higher because **Chicken** has a much higher priority value ($10$) than secondary ingredients.

---

## 🛠️ Tech Stack

- **Frontend / UI**: [Streamlit](https://streamlit.io/)
- **Backend / Logic**: Python 3.10+
- **Database**: [MongoDB](https://www.mongodb.com/) + [PyMongo](https://pymongo.readthedocs.io/)
- **Environment Management**: `python-dotenv`

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10 or newer
- MongoDB installed locally (or a MongoDB Atlas connection string)

### 2. Clone and Setup Environment

```bash
cd "d:/food rec"
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Ensure `MONGODB_URI` points to your MongoDB instance:

```env
MONGODB_URI=mongodb://localhost:27017
```

### 4. Seed the Database

Run the seed script to populate MongoDB with 36 ingredients (with priority weights) and 20 realistic recipes:

```bash
python seed.py
```

### 5. Launch the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

---

## 📋 Ingredient Priority Tiers (Stored in MongoDB)

| Tier | Priority | Category | Examples |
|------|----------|----------|----------|
| **1** | `10` | Main (Protein) | Chicken, Egg, Fish, Mutton, Prawns |
| **2** | `9` | Main (Veg) | Mushroom, Paneer |
| **3** | `8` | Main (Vegan / Legumes) | Tofu, Chickpeas, Dal (Lentils) |
| **4** | `5–6` | Major (Vegetables & Staples) | Potato, Cauliflower, Spinach, Peas, Tomato, Onion, Carrot, Rice |
| **5** | `2–3` | Supporting (Aromatics & Spices) | Garlic, Ginger, Green Chili, Cumin, Turmeric, Garam Masala |
| **6** | `1` | Basic (Pantry) | Salt, Pepper, Oil, Coriander, Lemon |

---

## 🛡️ Error Handling & Reliability

- **MongoDB Offline**: Shows a friendly connection failure screen with actionable instructions without crashing.
- **Empty Selection**: "Find Recipes" button is automatically disabled when no ingredients are selected.
- **Zero Matches**: Displays an intuitive empty-state screen with suggestions to adjust ingredients.
