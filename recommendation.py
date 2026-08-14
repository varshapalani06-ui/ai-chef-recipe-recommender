"""
recommendation.py — Real cooking-grounded recipe recommendation engine.

Classifies ingredients into 3 cooking levels:
1. MAIN (Proteins & primary dish-defining ingredients)
   - Highest weight when matched
   - Heavy penalty when missing in a recipe
2. SECONDARY (Identifying vegetables & staples)
   - Medium weight when matched
   - Moderate penalty when missing in a recipe
3. PANTRY (Aromatics, spices, fats, seasoning)
   - Low weight when matched
   - Zero / negligible penalty when missing in a recipe
   - Pantry-only queries are dampened to reflect low recommendation confidence
"""

from database import get_ingredient_details, get_all_recipes

# Weight multipliers by ingredient type
TYPE_WEIGHTS = {
    "MAIN": 10.0,
    "SECONDARY": 3.0,
    "PANTRY": 0.4,
}

# Penalty factors for missing ingredients
MISSING_MAIN_PENALTY = 0.15        # Multiply score by 0.15 if a recipe's MAIN ingredient is missing
SECONDARY_BASE_FACTOR = 0.65       # Base multiplier for secondary ingredients
SECONDARY_VARIABLE_FACTOR = 0.35   # Proportional multiplier for matched secondary ratio
PANTRY_ONLY_CAP = 20.0             # Maximum score allowed when user selects ONLY pantry items


def score_recipes(selected_ingredient_names):
    """
    Scores all recipes against user-selected ingredients using real cooking logic.

    Args:
        selected_ingredient_names: list of ingredient name strings.

    Returns:
        List of dicts sorted by final_score descending with detailed categorization.
    """
    if not selected_ingredient_names:
        return []

    # Normalize user input
    user_set = {name.lower().strip() for name in selected_ingredient_names if name}

    # Fetch all recipes from MongoDB
    recipes = get_all_recipes()
    if not recipes:
        return []

    # Collect all unique ingredient names
    all_names = set(user_set)
    for recipe in recipes:
        for ing in recipe.get("ingredients", []):
            all_names.add(ing.lower().strip())

    # Fetch details (priority and type) from MongoDB
    details_map_raw = get_ingredient_details(list(all_names))
    details_map = {k.lower().strip(): v for k, v in details_map_raw.items()}

    # Analyze user's ingredient profile
    user_main_count = sum(1 for ing in user_set if details_map.get(ing, {}).get("type") == "MAIN")
    user_sec_count = sum(1 for ing in user_set if details_map.get(ing, {}).get("type") == "SECONDARY")
    user_pantry_count = sum(1 for ing in user_set if details_map.get(ing, {}).get("type") == "PANTRY")
    is_pantry_only = (user_main_count == 0 and user_sec_count == 0 and user_pantry_count > 0)

    results = []

    for recipe in recipes:
        recipe_ingredients = [ing.lower().strip() for ing in recipe.get("ingredients", [])]
        if not recipe_ingredients:
            continue

        recipe_set = set(recipe_ingredients)
        matched_set = user_set & recipe_set
        missing_set = recipe_set - user_set

        if not matched_set:
            continue  # Skip recipes with zero overlap

        # Categorize matched ingredients
        matched_main = []
        matched_secondary = []
        matched_pantry = []
        for ing in matched_set:
            itype = details_map.get(ing, {}).get("type", "PANTRY")
            if itype == "MAIN":
                matched_main.append(ing.title())
            elif itype == "SECONDARY":
                matched_secondary.append(ing.title())
            else:
                matched_pantry.append(ing.title())

        # Categorize missing ingredients
        missing_main = []
        missing_secondary = []
        missing_pantry = []
        for ing in missing_set:
            itype = details_map.get(ing, {}).get("type", "PANTRY")
            if itype == "MAIN":
                missing_main.append(ing.title())
            elif itype == "SECONDARY":
                missing_secondary.append(ing.title())
            else:
                missing_pantry.append(ing.title())

        # Calculate weighted scores based on priority and type
        matched_weight = 0.0
        for ing in matched_set:
            prio = details_map.get(ing, {}).get("priority", 1)
            itype = details_map.get(ing, {}).get("type", "PANTRY")
            type_mult = TYPE_WEIGHTS.get(itype, 0.4)
            matched_weight += (prio * type_mult)

        total_weight = 0.0
        for ing in recipe_ingredients:
            prio = details_map.get(ing, {}).get("priority", 1)
            itype = details_map.get(ing, {}).get("type", "PANTRY")
            type_mult = TYPE_WEIGHTS.get(itype, 0.4)
            total_weight += (prio * type_mult)

        base_relevance = (matched_weight / total_weight) * 100.0 if total_weight > 0 else 0.0

        # --- COOKING LOGIC PENALTIES ---
        
        # 1. Main Ingredient Penalty:
        # If recipe defines a MAIN ingredient (e.g. Chicken in Butter Chicken, Fish in Fish Fry)
        # but user has NOT selected it, the recipe is not realistically cookable.
        recipe_mains = [ing for ing in recipe_ingredients if details_map.get(ing, {}).get("type") == "MAIN"]
        if recipe_mains:
            matched_mains = [ing for ing in recipe_mains if ing in user_set]
            if len(matched_mains) == 0:
                main_factor = MISSING_MAIN_PENALTY  # 0.15 strong penalty
            else:
                main_factor = len(matched_mains) / len(recipe_mains)
        else:
            # Recipe has no MAIN ingredient (e.g. pure vegetable side dish)
            main_factor = 1.0

        # 2. Secondary Ingredient Penalty:
        # Missing secondary vegetables/staples causes moderate penalty
        recipe_secs = [ing for ing in recipe_ingredients if details_map.get(ing, {}).get("type") == "SECONDARY"]
        if recipe_secs:
            matched_secs = [ing for ing in recipe_secs if ing in user_set]
            sec_ratio = len(matched_secs) / len(recipe_secs)
            sec_factor = SECONDARY_BASE_FACTOR + (SECONDARY_VARIABLE_FACTOR * sec_ratio)
        else:
            sec_factor = 1.0

        # 3. Missing Pantry:
        # Zero penalty for missing pantry items (spices/oils are easily assumed/substituted)
        pantry_factor = 1.0

        # Combined cooking score
        cooking_score = base_relevance * main_factor * sec_factor * pantry_factor

        # 4. Pantry-only safeguard:
        if is_pantry_only:
            cooking_score = min(cooking_score, PANTRY_ONLY_CAP)

        # Match percentage (for user reference)
        match_percentage = (len(matched_set) / len(recipe_ingredients)) * 100.0

        # Recommendation confidence
        if cooking_score >= 60.0:
            confidence = "High"
        elif cooking_score >= 30.0:
            confidence = "Medium"
        else:
            confidence = "Low"

        results.append({
            "recipe": recipe,
            "matched": sorted([ing.title() for ing in matched_set]),
            "missing": sorted([ing.title() for ing in missing_set]),
            "matched_main": sorted(matched_main),
            "matched_secondary": sorted(matched_secondary),
            "matched_pantry": sorted(matched_pantry),
            "missing_main": sorted(missing_main),
            "missing_secondary": sorted(missing_secondary),
            "missing_pantry": sorted(missing_pantry),
            "has_main_match": len(matched_main) > 0,
            "missing_main_count": len(missing_main),
            "match_percentage": round(match_percentage, 1),
            "final_score": round(min(cooking_score, 100.0), 1),
            "confidence": confidence,
            "is_pantry_only": is_pantry_only,
        })

    # Rank recipes:
    # 1. Higher final score first
    # 2. Recipes matching MAIN ingredients before those without
    # 3. Match percentage as tiebreaker
    results.sort(
        key=lambda r: (
            r["final_score"],
            1 if r["has_main_match"] else 0,
            r["match_percentage"]
        ),
        reverse=True
    )

    return results
