"""
test_cases.py — Automated verification for the 6 culinary recommendation scenarios.
"""

from recommendation import score_recipes


def test_scenario(title, ingredients, expected_dominance, max_allowed_score=None):
    print("=" * 60)
    print(f"TEST: {title}")
    print(f"Ingredients: {ingredients}")
    print("-" * 60)
    results = score_recipes(ingredients)

    if not results:
        print("  [ERROR] No results returned!")
        return False

    print(f"Total matching recipes: {len(results)}")
    print("Top 5 Recommendations:")
    for idx, r in enumerate(results[:5], 1):
        name = r["recipe"]["name"]
        score = r["final_score"]
        conf = r["confidence"]
        main_m = r["matched_main"]
        miss_m = r["missing_main"]
        print(f"  {idx}. {name:<25} Score: {score:>5.1f}% [{conf}] | Matched Main: {main_m} | Missing Main: {miss_m}")

    top_names = [r["recipe"]["name"] for r in results[:3]]

    if expected_dominance:
        passed = any(expected_dominance.lower() in name.lower() for name in top_names)
        if passed:
            print(f"\n[PASS] Top results dominated by: '{expected_dominance}'")
        else:
            print(f"\n[FAIL] Expected dominance by '{expected_dominance}', but got {top_names}")
        return passed

    if max_allowed_score is not None:
        top_score = results[0]["final_score"]
        passed = top_score <= max_allowed_score
        if passed:
            print(f"\n[PASS] Pantry-only query properly dampened (Top Score: {top_score}% <= {max_allowed_score}%)")
        else:
            print(f"\n[FAIL] Score too high for pantry-only query (Top Score: {top_score}% > {max_allowed_score}%)")
        return passed

    return True


if __name__ == "__main__":
    all_passed = True

    # 1. Chicken + Salt + Oil
    t1 = test_scenario(
        "1. Chicken + Salt + Oil",
        ["Chicken", "Salt", "Oil"],
        expected_dominance="Chicken"
    )
    all_passed = all_passed and t1

    # 2. Mushroom + Salt + Oil
    t2 = test_scenario(
        "2. Mushroom + Salt + Oil",
        ["Mushroom", "Salt", "Oil"],
        expected_dominance="Mushroom"
    )
    all_passed = all_passed and t2

    # 3. Egg + Onion + Pepper
    t3 = test_scenario(
        "3. Egg + Onion + Pepper",
        ["Egg", "Onion", "Pepper"],
        expected_dominance="Egg"
    )
    all_passed = all_passed and t3

    # 4. Chicken + Mushroom + Onion + Salt + Oil
    t4 = test_scenario(
        "4. Chicken + Mushroom + Onion + Salt + Oil",
        ["Chicken", "Mushroom", "Onion", "Salt", "Oil"],
        expected_dominance="Chicken"  # or Mushroom
    )
    all_passed = all_passed and t4

    # 5. Only Salt + Oil + Pepper
    t5 = test_scenario(
        "5. Only Salt + Oil + Pepper (Pantry only)",
        ["Salt", "Oil", "Pepper"],
        expected_dominance=None,
        max_allowed_score=20.0
    )
    all_passed = all_passed and t5

    # 6. Chicken + Onion + Garlic
    t6 = test_scenario(
        "6. Chicken + Onion + Garlic",
        ["Chicken", "Onion", "Garlic"],
        expected_dominance="Chicken"
    )
    all_passed = all_passed and t6

    print("\n" + "=" * 60)
    if all_passed:
        print("[SUCCESS] ALL 6 TEST CASES PASSED PERFECTLY!")
    else:
        print("[FAILURE] Some test cases failed.")
    print("=" * 60)
