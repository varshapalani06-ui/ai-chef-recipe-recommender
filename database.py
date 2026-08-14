"""
database.py — MongoDB connection and database operations.

Handles connecting to MongoDB, and provides functions to
read ingredients and recipes from the database.
"""

import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from bson import ObjectId

load_dotenv()

# Module-level client (lazy initialized)
_client = None
_db = None


def get_database():
    """
    Returns the MongoDB database handle.
    Uses a module-level singleton so we don't open a new connection every call.
    """
    global _client, _db

    if _db is not None:
        return _db

    uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")

    try:
        _client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        # Force a connection check
        _client.admin.command("ping")
        _db = _client["recipe_app"]
        return _db
    except (ConnectionFailure, ServerSelectionTimeoutError) as e:
        raise ConnectionError(
            f"Could not connect to MongoDB at '{uri}'. "
            f"Make sure MongoDB is running.\n\nError: {e}"
        )


def check_connection():
    """Returns True if MongoDB is reachable, False otherwise."""
    try:
        get_database()
        return True
    except ConnectionError:
        return False


# ─── Ingredient Operations ───────────────────────────────────────────

def get_all_ingredients():
    """Returns all ingredients sorted by name."""
    try:
        db = get_database()
        ingredients = list(db.ingredients.find({}, {"_id": 0}).sort("name", 1))
        return ingredients
    except Exception as e:
        print(f"Error fetching ingredients: {e}")
        return []


def get_ingredients_by_type():
    """Returns ingredients grouped by their type (Main, Major, Supporting, Basic)."""
    try:
        ingredients = get_all_ingredients()
        grouped = {}
        for ing in ingredients:
            ing_type = ing.get("type", "Other")
            if ing_type not in grouped:
                grouped[ing_type] = []
            grouped[ing_type].append(ing)
        return grouped
    except Exception as e:
        print(f"Error grouping ingredients: {e}")
        return {}


def get_ingredient_details(names):
    """
    Given a list of ingredient names, returns a dict of:
    {name: {"priority": priority, "type": type}}
    Case-insensitive matching against MongoDB documents.
    Falls back to priority=1, type="PANTRY" for any ingredient not found.
    """
    try:
        db = get_database()
        all_docs = list(db.ingredients.find({}, {"_id": 0, "name": 1, "priority": 1, "type": 1}))
        lookup = {
            doc["name"].lower().strip(): {
                "priority": doc.get("priority", 1),
                "type": doc.get("type", "PANTRY")
            }
            for doc in all_docs
        }

        detail_map = {}
        for name in names:
            norm = name.lower().strip()
            if norm in lookup:
                detail_map[name] = lookup[norm]
            else:
                detail_map[name] = {"priority": 1, "type": "PANTRY"}

        return detail_map
    except Exception as e:
        print(f"Error fetching ingredient details: {e}")
        return {name: {"priority": 1, "type": "PANTRY"} for name in names}


def get_ingredient_priorities(names):
    """
    Given a list of ingredient names, returns a dict of {name: priority}.
    Falls back to priority=1 for any ingredient not found in the database.
    """
    try:
        details = get_ingredient_details(names)
        return {k: v["priority"] for k, v in details.items()}
    except Exception as e:
        print(f"Error fetching priorities: {e}")
        return {name: 1 for name in names}


# ─── Recipe Operations ───────────────────────────────────────────────

def get_all_recipes():
    """Returns all recipes from the database."""
    try:
        db = get_database()
        recipes = list(db.recipes.find({}))
        # Convert ObjectId to string for easier handling
        for recipe in recipes:
            recipe["_id"] = str(recipe["_id"])
        return recipes
    except Exception as e:
        print(f"Error fetching recipes: {e}")
        return []


def get_recipe_by_id(recipe_id):
    """Returns a single recipe by its ID."""
    try:
        db = get_database()
        recipe = db.recipes.find_one({"_id": ObjectId(recipe_id)})
        if recipe:
            recipe["_id"] = str(recipe["_id"])
        return recipe
    except Exception as e:
        print(f"Error fetching recipe {recipe_id}: {e}")
        return None
