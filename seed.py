"""
seed.py — Populates MongoDB with sample ingredients and recipes.

Run this once to set up the database:
    python seed.py

It will drop existing data and insert fresh seed data.
"""

import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

load_dotenv()


def get_seed_ingredients():
    """Returns a list of ingredient documents to insert."""
    return [
        # 1. MAIN INGREDIENTS (Define what the dish fundamentally is)
        {"name": "Chicken", "priority": 10, "type": "MAIN"},
        {"name": "Egg", "priority": 10, "type": "MAIN"},
        {"name": "Fish", "priority": 10, "type": "MAIN"},
        {"name": "Mutton", "priority": 10, "type": "MAIN"},
        {"name": "Prawns", "priority": 10, "type": "MAIN"},
        {"name": "Mushroom", "priority": 9, "type": "MAIN"},
        {"name": "Paneer", "priority": 9, "type": "MAIN"},
        {"name": "Tofu", "priority": 8, "type": "MAIN"},
        {"name": "Chickpeas", "priority": 8, "type": "MAIN"},
        {"name": "Dal (Lentils)", "priority": 8, "type": "MAIN"},

        # 2. SECONDARY INGREDIENTS (Help identify the recipe, vegetables & staples)
        {"name": "Potato", "priority": 6, "type": "SECONDARY"},
        {"name": "Cauliflower", "priority": 6, "type": "SECONDARY"},
        {"name": "Spinach", "priority": 6, "type": "SECONDARY"},
        {"name": "Peas", "priority": 5, "type": "SECONDARY"},
        {"name": "Tomato", "priority": 5, "type": "SECONDARY"},
        {"name": "Onion", "priority": 5, "type": "SECONDARY"},
        {"name": "Carrot", "priority": 5, "type": "SECONDARY"},
        {"name": "Capsicum", "priority": 5, "type": "SECONDARY"},
        {"name": "Cabbage", "priority": 5, "type": "SECONDARY"},
        {"name": "Rice", "priority": 5, "type": "SECONDARY"},
        {"name": "Green Chili", "priority": 4, "type": "SECONDARY"},

        # 3. PANTRY INGREDIENTS (Common aromatics, spices, fats, seasoning)
        {"name": "Garlic", "priority": 2, "type": "PANTRY"},
        {"name": "Ginger", "priority": 2, "type": "PANTRY"},
        {"name": "Cumin", "priority": 2, "type": "PANTRY"},
        {"name": "Turmeric", "priority": 2, "type": "PANTRY"},
        {"name": "Garam Masala", "priority": 2, "type": "PANTRY"},
        {"name": "Red Chili Powder", "priority": 2, "type": "PANTRY"},
        {"name": "Coriander Powder", "priority": 2, "type": "PANTRY"},
        {"name": "Butter", "priority": 2, "type": "PANTRY"},
        {"name": "Cream", "priority": 2, "type": "PANTRY"},
        {"name": "Yogurt", "priority": 2, "type": "PANTRY"},
        {"name": "Salt", "priority": 1, "type": "PANTRY"},
        {"name": "Pepper", "priority": 1, "type": "PANTRY"},
        {"name": "Oil", "priority": 1, "type": "PANTRY"},
        {"name": "Coriander", "priority": 1, "type": "PANTRY"},
        {"name": "Lemon", "priority": 1, "type": "PANTRY"},
    ]


def get_seed_recipes():
    """Returns a list of recipe documents to insert."""
    return [
        {
            "name": "Butter Chicken",
            "description": "Creamy, rich tomato-based chicken curry. A North Indian classic loved worldwide.",
            "ingredients": ["Chicken", "Butter", "Cream", "Tomato", "Onion", "Garlic", "Ginger", "Garam Masala", "Red Chili Powder", "Turmeric", "Salt", "Oil", "Coriander"],
            "instructions": [
                "Marinate chicken pieces with yogurt, turmeric, red chili powder, and salt for 30 minutes.",
                "Heat oil and butter in a pan. Fry the marinated chicken until golden brown. Set aside.",
                "In the same pan, sauté chopped onions until golden. Add ginger-garlic paste and cook for 2 minutes.",
                "Add pureed tomatoes, red chili powder, garam masala, and salt. Cook for 10 minutes until oil separates.",
                "Add the fried chicken to the gravy. Simmer for 15 minutes on low heat.",
                "Stir in cream and butter. Cook for 5 more minutes.",
                "Garnish with fresh coriander and serve hot with naan or rice."
            ],
            "cooking_time": "45 mins",
            "difficulty": "Medium",
            "category": "Non-Veg Curry",
            "image": "🍗"
        },
        {
            "name": "Chicken Biryani",
            "description": "Fragrant layered rice dish with spiced chicken. The king of Indian rice dishes.",
            "ingredients": ["Chicken", "Rice", "Onion", "Tomato", "Yogurt", "Garlic", "Ginger", "Garam Masala", "Turmeric", "Green Chili", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Wash and soak basmati rice for 30 minutes. Parboil rice with whole spices until 70% cooked. Drain.",
                "Marinate chicken with yogurt, ginger-garlic paste, turmeric, red chili powder, and salt for 1 hour.",
                "Heat oil in a heavy-bottomed pot. Fry sliced onions until deep golden brown.",
                "Add marinated chicken and chopped tomatoes. Cook on high heat for 10 minutes.",
                "Layer the parboiled rice over the chicken. Sprinkle fried onions, green chilies, and coriander.",
                "Seal the pot with a tight lid (or dough). Cook on low heat for 25 minutes (dum).",
                "Gently mix layers before serving. Serve with raita."
            ],
            "cooking_time": "90 mins",
            "difficulty": "Hard",
            "category": "Non-Veg Rice",
            "image": "🍚"
        },
        {
            "name": "Egg Curry",
            "description": "Boiled eggs simmered in a spiced onion-tomato gravy. Quick and protein-rich.",
            "ingredients": ["Egg", "Onion", "Tomato", "Garlic", "Ginger", "Turmeric", "Red Chili Powder", "Garam Masala", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Boil eggs for 10 minutes, peel, and make small slits on the surface.",
                "Heat oil in a pan. Lightly fry the boiled eggs until golden. Set aside.",
                "In the same oil, sauté chopped onions until golden brown.",
                "Add ginger-garlic paste and cook for 2 minutes until raw smell goes away.",
                "Add chopped tomatoes, turmeric, red chili powder, and salt. Cook until tomatoes are soft.",
                "Add water to make the gravy. Bring to a boil, then add garam masala.",
                "Add the fried eggs to the gravy. Simmer for 10 minutes. Garnish with coriander."
            ],
            "cooking_time": "30 mins",
            "difficulty": "Easy",
            "category": "Non-Veg Curry",
            "image": "🥚"
        },
        {
            "name": "Fish Fry",
            "description": "Crispy pan-fried fish marinated in spices. A South Indian-style appetizer.",
            "ingredients": ["Fish", "Onion", "Garlic", "Ginger", "Turmeric", "Red Chili Powder", "Lemon", "Pepper", "Salt", "Oil"],
            "instructions": [
                "Clean and wash fish pieces. Pat dry with a paper towel.",
                "Make a paste of garlic, ginger, turmeric, red chili powder, pepper, salt, and lemon juice.",
                "Coat fish pieces evenly with the marinade. Rest for 20 minutes.",
                "Heat oil in a shallow pan on medium heat.",
                "Place fish pieces in the pan. Fry for 4-5 minutes on each side until golden and crispy.",
                "Drain on paper towels. Serve hot with sliced onions and lemon wedges."
            ],
            "cooking_time": "30 mins",
            "difficulty": "Easy",
            "category": "Non-Veg Starter",
            "image": "🐟"
        },
        {
            "name": "Mutton Rogan Josh",
            "description": "Slow-cooked Kashmiri mutton curry with aromatic spices. Rich and deeply flavorful.",
            "ingredients": ["Mutton", "Onion", "Tomato", "Yogurt", "Garlic", "Ginger", "Garam Masala", "Red Chili Powder", "Coriander Powder", "Salt", "Oil"],
            "instructions": [
                "Wash mutton pieces. Marinate with yogurt, salt, and turmeric for 30 minutes.",
                "Heat oil in a heavy pot. Fry sliced onions until deep golden.",
                "Add ginger-garlic paste. Cook for 2 minutes.",
                "Add mutton pieces. Sear on high heat for 5 minutes until browned.",
                "Add chopped tomatoes, red chili powder, coriander powder, and salt. Mix well.",
                "Add 2 cups of water. Cover and cook on low heat for 60-90 minutes until mutton is tender.",
                "Add garam masala. Simmer for 5 more minutes. Serve with naan or steamed rice."
            ],
            "cooking_time": "120 mins",
            "difficulty": "Hard",
            "category": "Non-Veg Curry",
            "image": "🍖"
        },
        {
            "name": "Prawn Masala",
            "description": "Juicy prawns cooked in a spicy coconut-based gravy. A coastal Indian delicacy.",
            "ingredients": ["Prawns", "Onion", "Tomato", "Garlic", "Ginger", "Green Chili", "Turmeric", "Red Chili Powder", "Coriander", "Lemon", "Salt", "Oil"],
            "instructions": [
                "Clean, devein, and wash prawns. Marinate with turmeric, salt, and lemon juice for 15 minutes.",
                "Heat oil in a pan. Sauté chopped onions until soft and translucent.",
                "Add ginger-garlic paste and green chilies. Cook for 2 minutes.",
                "Add chopped tomatoes and cook until they break down into a sauce.",
                "Add red chili powder and salt. Cook for 3 minutes.",
                "Add the marinated prawns. Cook on medium heat for 8-10 minutes until prawns curl and turn pink.",
                "Garnish with fresh coriander and a squeeze of lemon. Serve with rice."
            ],
            "cooking_time": "25 mins",
            "difficulty": "Medium",
            "category": "Non-Veg Curry",
            "image": "🦐"
        },
        {
            "name": "Paneer Butter Masala",
            "description": "Soft paneer cubes in a creamy tomato-butter gravy. A vegetarian crowd-pleaser.",
            "ingredients": ["Paneer", "Butter", "Cream", "Tomato", "Onion", "Garlic", "Ginger", "Garam Masala", "Red Chili Powder", "Turmeric", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Cut paneer into cubes. Lightly fry in butter until golden on the edges. Set aside.",
                "In the same pan, sauté chopped onions in butter until soft.",
                "Add ginger-garlic paste and cook for 2 minutes.",
                "Add pureed tomatoes, red chili powder, turmeric, and salt. Cook for 10 minutes.",
                "Blend the gravy to a smooth consistency. Return to the pan.",
                "Add cream, garam masala, and the fried paneer. Simmer for 10 minutes.",
                "Garnish with coriander and a swirl of cream. Serve with naan or roti."
            ],
            "cooking_time": "35 mins",
            "difficulty": "Medium",
            "category": "Veg Curry",
            "image": "🧀"
        },
        {
            "name": "Mushroom Stir Fry",
            "description": "Quick stir-fried mushrooms with peppers and soy-inspired spices. Light and healthy.",
            "ingredients": ["Mushroom", "Capsicum", "Onion", "Garlic", "Ginger", "Green Chili", "Pepper", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Clean and slice mushrooms. Dice capsicum and onion.",
                "Heat oil in a wok or pan on high heat.",
                "Add chopped garlic and ginger. Stir fry for 30 seconds.",
                "Add onions and capsicum. Stir fry for 2-3 minutes until slightly charred.",
                "Add sliced mushrooms and green chilies. Toss on high heat for 5 minutes.",
                "Season with salt and pepper. Toss well.",
                "Garnish with fresh coriander. Serve as a side dish or with rice."
            ],
            "cooking_time": "15 mins",
            "difficulty": "Easy",
            "category": "Veg Starter",
            "image": "🍄"
        },
        {
            "name": "Aloo Gobi",
            "description": "Dry-roasted potatoes and cauliflower with turmeric and cumin. A homestyle classic.",
            "ingredients": ["Potato", "Cauliflower", "Onion", "Tomato", "Garlic", "Ginger", "Turmeric", "Cumin", "Red Chili Powder", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Peel and cube potatoes. Cut cauliflower into small florets.",
                "Heat oil in a pan. Add cumin seeds and let them splutter.",
                "Add chopped onions and sauté until golden.",
                "Add ginger-garlic paste, turmeric, and red chili powder. Cook for 1 minute.",
                "Add chopped tomatoes and cook until soft.",
                "Add potatoes and cauliflower. Mix well to coat with the masala.",
                "Cover and cook on low heat for 20-25 minutes, stirring occasionally, until vegetables are tender.",
                "Garnish with fresh coriander. Serve with roti."
            ],
            "cooking_time": "35 mins",
            "difficulty": "Easy",
            "category": "Veg Main",
            "image": "🥔"
        },
        {
            "name": "Palak Paneer",
            "description": "Paneer cubes in a smooth, vibrant spinach gravy. Iron-rich and delicious.",
            "ingredients": ["Paneer", "Spinach", "Onion", "Tomato", "Garlic", "Ginger", "Green Chili", "Cream", "Cumin", "Garam Masala", "Salt", "Oil"],
            "instructions": [
                "Blanch spinach leaves in boiling water for 2 minutes. Transfer to ice water. Blend into a smooth puree.",
                "Cut paneer into cubes. Lightly fry in oil until golden. Set aside.",
                "Heat oil in a pan. Add cumin seeds. Sauté chopped onions until golden.",
                "Add ginger-garlic paste and green chilies. Cook for 2 minutes.",
                "Add chopped tomatoes and cook until soft and mushy.",
                "Add the spinach puree, garam masala, and salt. Simmer for 10 minutes.",
                "Add paneer cubes and cream. Cook for 5 more minutes.",
                "Serve hot with naan, roti, or steamed rice."
            ],
            "cooking_time": "40 mins",
            "difficulty": "Medium",
            "category": "Veg Curry",
            "image": "🥬"
        },
        {
            "name": "Chicken Tikka",
            "description": "Charred, smoky chicken pieces marinated in yogurt and spices. Perfect appetizer.",
            "ingredients": ["Chicken", "Yogurt", "Garlic", "Ginger", "Red Chili Powder", "Turmeric", "Garam Masala", "Lemon", "Salt", "Oil"],
            "instructions": [
                "Cut chicken into bite-sized pieces.",
                "Mix yogurt, ginger-garlic paste, red chili powder, turmeric, garam masala, lemon juice, salt, and oil.",
                "Coat chicken pieces in the marinade. Refrigerate for at least 2 hours (overnight is best).",
                "Thread chicken onto skewers or place on a baking tray.",
                "Grill or bake at 220°C for 20-25 minutes, turning once halfway, until charred on the edges.",
                "Baste with a little oil or butter while cooking for extra flavor.",
                "Serve hot with mint chutney, sliced onions, and lemon wedges."
            ],
            "cooking_time": "40 mins",
            "difficulty": "Medium",
            "category": "Non-Veg Starter",
            "image": "🍗"
        },
        {
            "name": "Egg Fried Rice",
            "description": "Quick wok-fried rice with scrambled eggs and vegetables. A satisfying one-pot meal.",
            "ingredients": ["Egg", "Rice", "Onion", "Carrot", "Capsicum", "Garlic", "Green Chili", "Pepper", "Salt", "Oil"],
            "instructions": [
                "Cook rice and let it cool completely (day-old rice works best).",
                "Beat eggs with a pinch of salt. Scramble in a hot wok with oil. Set aside.",
                "In the same wok, heat oil. Add chopped garlic and green chilies.",
                "Add diced onions, carrots, and capsicum. Stir fry on high heat for 3-4 minutes.",
                "Add the cold cooked rice. Toss well on high heat for 3 minutes.",
                "Add scrambled eggs, salt, and pepper. Toss everything together.",
                "Serve hot as a standalone meal or with a side curry."
            ],
            "cooking_time": "20 mins",
            "difficulty": "Easy",
            "category": "Non-Veg Rice",
            "image": "🍳"
        },
        {
            "name": "Tofu Stir Fry",
            "description": "Crispy tofu tossed with colorful vegetables in a savory sauce. Protein-packed and vegan.",
            "ingredients": ["Tofu", "Capsicum", "Onion", "Carrot", "Garlic", "Ginger", "Green Chili", "Pepper", "Salt", "Oil"],
            "instructions": [
                "Press tofu to remove excess water. Cut into cubes.",
                "Heat oil in a wok. Fry tofu cubes until golden and crispy on all sides. Set aside.",
                "In the same wok, add garlic, ginger, and green chilies. Stir fry for 30 seconds.",
                "Add sliced onions, capsicum, and carrots. Stir fry on high heat for 3-4 minutes.",
                "Return the fried tofu to the wok. Season with salt and pepper.",
                "Toss everything together for 2 minutes.",
                "Serve hot with steamed rice or noodles."
            ],
            "cooking_time": "25 mins",
            "difficulty": "Easy",
            "category": "Veg Main",
            "image": "🫘"
        },
        {
            "name": "Mutton Biryani",
            "description": "Aromatic layered rice with slow-cooked spiced mutton. A royal celebration dish.",
            "ingredients": ["Mutton", "Rice", "Onion", "Tomato", "Yogurt", "Garlic", "Ginger", "Garam Masala", "Turmeric", "Green Chili", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Wash and soak basmati rice for 30 minutes.",
                "Marinate mutton with yogurt, ginger-garlic paste, garam masala, turmeric, and salt for 2 hours.",
                "Heat oil in a heavy pot. Fry sliced onions until deep brown and crispy.",
                "Add marinated mutton and chopped tomatoes. Cook on high heat for 10 minutes.",
                "Add 1 cup of water. Cover and cook mutton on low heat for 45 minutes until tender.",
                "Parboil rice until 70% cooked. Drain and layer over the mutton.",
                "Sprinkle fried onions, green chilies, and coriander. Seal the pot.",
                "Cook on very low heat (dum) for 30 minutes. Gently mix before serving."
            ],
            "cooking_time": "150 mins",
            "difficulty": "Hard",
            "category": "Non-Veg Rice",
            "image": "🍖"
        },
        {
            "name": "Prawn Fried Rice",
            "description": "Wok-tossed rice with juicy prawns and crunchy vegetables. Fast and flavorful.",
            "ingredients": ["Prawns", "Rice", "Egg", "Onion", "Carrot", "Capsicum", "Garlic", "Green Chili", "Pepper", "Salt", "Oil"],
            "instructions": [
                "Cook rice and let it cool completely.",
                "Clean and devein prawns. Season with salt, pepper, and a pinch of turmeric.",
                "Heat oil in a wok. Stir fry prawns for 3-4 minutes until pink. Set aside.",
                "Scramble eggs in the same wok. Set aside.",
                "Add more oil. Stir fry garlic, green chilies, onions, carrots, and capsicum for 3 minutes.",
                "Add cold rice. Toss on high heat for 3 minutes.",
                "Return prawns and scrambled eggs. Add salt and pepper. Toss well.",
                "Serve hot with soy sauce on the side."
            ],
            "cooking_time": "25 mins",
            "difficulty": "Easy",
            "category": "Non-Veg Rice",
            "image": "🦐"
        },
        {
            "name": "Vegetable Pulao",
            "description": "Lightly spiced rice cooked with mixed vegetables. A fragrant, one-pot meal.",
            "ingredients": ["Rice", "Potato", "Carrot", "Peas", "Onion", "Garlic", "Ginger", "Cumin", "Garam Masala", "Green Chili", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Wash and soak basmati rice for 20 minutes. Drain.",
                "Dice potato and carrot into small cubes.",
                "Heat oil in a pot. Add cumin seeds and let them splutter.",
                "Add sliced onions and sauté until light golden.",
                "Add ginger-garlic paste and green chilies. Cook for 1 minute.",
                "Add diced potatoes, carrots, and peas. Stir fry for 3 minutes.",
                "Add drained rice and gently mix. Add water (1:1.5 rice-to-water ratio), salt, and garam masala.",
                "Bring to a boil, then cover and cook on low heat for 15 minutes until rice is fluffy.",
                "Garnish with coriander. Serve with raita."
            ],
            "cooking_time": "35 mins",
            "difficulty": "Easy",
            "category": "Veg Rice",
            "image": "🍚"
        },
        {
            "name": "Dal Tadka",
            "description": "Yellow lentils tempered with cumin, garlic, and ghee. Everyday Indian comfort food.",
            "ingredients": ["Dal (Lentils)", "Onion", "Tomato", "Garlic", "Ginger", "Cumin", "Turmeric", "Red Chili Powder", "Butter", "Green Chili", "Coriander", "Salt"],
            "instructions": [
                "Wash dal thoroughly. Pressure cook with water, turmeric, and salt for 3-4 whistles.",
                "Mash the cooked dal to a smooth consistency. Adjust water for desired thickness.",
                "For the tadka (tempering): heat butter in a small pan.",
                "Add cumin seeds. When they splutter, add chopped garlic and sauté until golden.",
                "Add sliced onions and green chilies. Cook until onions are soft.",
                "Add chopped tomatoes and red chili powder. Cook until tomatoes break down.",
                "Pour the hot tadka over the cooked dal. Stir well.",
                "Garnish with fresh coriander. Serve hot with steamed rice or roti."
            ],
            "cooking_time": "30 mins",
            "difficulty": "Easy",
            "category": "Veg Curry",
            "image": "🫕"
        },
        {
            "name": "Chole (Chickpea Curry)",
            "description": "Spiced chickpea curry with tangy tomato base. A Punjabi classic full of flavor.",
            "ingredients": ["Chickpeas", "Onion", "Tomato", "Garlic", "Ginger", "Garam Masala", "Cumin", "Red Chili Powder", "Coriander Powder", "Turmeric", "Green Chili", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Soak chickpeas overnight. Pressure cook with salt until soft (or use canned chickpeas, drained).",
                "Heat oil in a pan. Add cumin seeds and let them splutter.",
                "Add finely chopped onions. Sauté until deep golden brown.",
                "Add ginger-garlic paste and green chilies. Cook for 2 minutes.",
                "Add pureed tomatoes, turmeric, red chili powder, coriander powder, and salt.",
                "Cook the masala for 10 minutes until oil separates.",
                "Add cooked chickpeas and 1 cup of water. Simmer for 20 minutes.",
                "Add garam masala. Mash a few chickpeas to thicken the gravy.",
                "Garnish with fresh coriander. Serve with bhature or rice."
            ],
            "cooking_time": "50 mins",
            "difficulty": "Medium",
            "category": "Veg Curry",
            "image": "🫘"
        },
        {
            "name": "Matar Paneer",
            "description": "Soft paneer and green peas in a mild tomato-based gravy. A family favorite.",
            "ingredients": ["Paneer", "Peas", "Onion", "Tomato", "Garlic", "Ginger", "Cream", "Garam Masala", "Turmeric", "Red Chili Powder", "Coriander", "Salt", "Oil"],
            "instructions": [
                "Cut paneer into cubes. Lightly fry until golden. Set aside.",
                "Heat oil in a pan. Sauté chopped onions until golden.",
                "Add ginger-garlic paste and cook for 2 minutes.",
                "Add pureed tomatoes, turmeric, red chili powder, and salt. Cook for 8 minutes.",
                "Add peas and half a cup of water. Simmer for 10 minutes until peas are cooked.",
                "Add fried paneer cubes and cream. Cook for 5 more minutes.",
                "Sprinkle garam masala and garnish with fresh coriander.",
                "Serve hot with naan, roti, or jeera rice."
            ],
            "cooking_time": "35 mins",
            "difficulty": "Medium",
            "category": "Veg Curry",
            "image": "🧀"
        },
        {
            "name": "Chicken Fried Rice",
            "description": "Indo-Chinese style fried rice with chicken and vegetables. Quick weeknight dinner.",
            "ingredients": ["Chicken", "Rice", "Egg", "Onion", "Carrot", "Capsicum", "Garlic", "Green Chili", "Pepper", "Salt", "Oil"],
            "instructions": [
                "Cook rice and let it cool completely. Day-old rice is ideal.",
                "Cut chicken into small bite-sized pieces. Season with salt and pepper.",
                "Heat oil in a wok. Cook chicken pieces until golden and cooked through. Set aside.",
                "Scramble eggs in the same wok. Set aside.",
                "Add oil. Stir fry garlic and green chilies for 30 seconds.",
                "Add diced onions, carrots, and capsicum. Stir fry for 3 minutes on high heat.",
                "Add cold rice, cooked chicken, and scrambled eggs. Toss on high heat for 3 minutes.",
                "Season with salt and pepper. Serve hot."
            ],
            "cooking_time": "25 mins",
            "difficulty": "Easy",
            "category": "Non-Veg Rice",
            "image": "🍗"
        },
    ]


def seed_database():
    """Connects to MongoDB and inserts seed data."""
    uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")

    print(f"Connecting to MongoDB at: {uri}")
    print("-" * 50)

    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("[OK] Connected to MongoDB successfully.\n")
    except (ConnectionFailure, ServerSelectionTimeoutError) as e:
        print(f"[ERROR] Could not connect to MongoDB: {e}")
        print("  Make sure MongoDB is running and the URI in .env is correct.")
        sys.exit(1)

    db = client["recipe_app"]

    # --- Seed Ingredients ---
    print("Seeding ingredients...")
    db.ingredients.drop()
    ingredients = get_seed_ingredients()
    db.ingredients.insert_many(ingredients)
    print(f"  [OK] Inserted {len(ingredients)} ingredients.")

    # Create an index on ingredient name for fast lookups
    db.ingredients.create_index("name", unique=True)
    print("  [OK] Created index on ingredients.name.")

    # --- Seed Recipes ---
    print("\nSeeding recipes...")
    db.recipes.drop()
    recipes = get_seed_recipes()
    db.recipes.insert_many(recipes)
    print(f"  [OK] Inserted {len(recipes)} recipes.")

    # Create a text index on recipe name for search
    db.recipes.create_index("name")
    print("  [OK] Created index on recipes.name.")

    # --- Summary ---
    print("\n" + "=" * 50)
    print("Seed completed successfully!")
    print(f"  Database:    recipe_app")
    print(f"  Ingredients: {db.ingredients.count_documents({})}")
    print(f"  Recipes:     {db.recipes.count_documents({})}")
    print("=" * 50)

    # Print ingredient priority table
    print("\nIngredient Priorities:")
    print(f"  {'Name':<20} {'Priority':<10} {'Type':<12}")
    print(f"  {'-'*20} {'-'*10} {'-'*12}")
    for ing in sorted(ingredients, key=lambda x: (-x["priority"], x["name"])):
        print(f"  {ing['name']:<20} {ing['priority']:<10} {ing['type']:<12}")

    client.close()


if __name__ == "__main__":
    seed_database()
