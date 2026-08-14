"""
app.py — Streamlit UI for the Ingredient-Priority Recipe Recommendation app.

Run with:
    streamlit run app.py
"""

import streamlit as st
from database import (
    check_connection,
    get_all_ingredients,
    get_ingredients_by_type,
    get_ingredient_details,
    get_recipe_by_id,
)
from recommendation import score_recipes

# ─── Page Configuration ──────────────────────────────────────────────

st.set_page_config(
    page_title="AI Chef — Ingredient Recipe Recommendation",
    page_icon="👨‍🍳",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ──────────────────────────────────────────────────────

st.markdown("""
<style>
    /* Clean modern font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    [data-testid="stSidebar"] {
        background-color: #fafaf9;
        border-right: 1px solid #e7e5e4;
    }

    /* Recipe card */
    .recipe-card {
        background: #ffffff;
        border: 1px solid #e7e5e4;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .recipe-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(0,0,0,0.06);
    }

    /* Card emoji/image area */
    .card-image {
        font-size: 44px;
        text-align: center;
        padding: 16px 0;
        background: #fef3c7;
        border-radius: 8px;
        margin-bottom: 12px;
    }

    /* Card title */
    .card-title {
        font-size: 18px;
        font-weight: 700;
        color: #1c1917;
        margin-bottom: 4px;
    }

    /* Card description */
    .card-desc {
        font-size: 13px;
        color: #78716c;
        margin-bottom: 12px;
        line-height: 1.4;
        min-height: 38px;
    }

    /* Confidence & Score badges */
    .badge-score-high {
        display: inline-block;
        background: #065f46;
        color: white;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        margin-right: 6px;
    }
    .badge-score-med {
        display: inline-block;
        background: #b45309;
        color: white;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        margin-right: 6px;
    }
    .badge-score-low {
        display: inline-block;
        background: #64748b;
        color: white;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        margin-right: 6px;
    }

    .badge-match {
        display: inline-block;
        background: #1e40af;
        color: white;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin-right: 6px;
    }

    .info-badge {
        display: inline-block;
        background: #f5f5f4;
        color: #57534e;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        margin-right: 4px;
        margin-top: 4px;
    }

    /* Categorized ingredient tags */
    .tag-main-have {
        display: inline-block;
        background: #dcfce7;
        color: #15803d;
        border: 1px solid #86efac;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 700;
        margin: 2px;
    }
    .tag-sec-have {
        display: inline-block;
        background: #e0f2fe;
        color: #0369a1;
        border: 1px solid #bae6fd;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        margin: 2px;
    }
    .tag-pantry-have {
        display: inline-block;
        background: #f1f5f9;
        color: #475569;
        border: 1px solid #e2e8f0;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        margin: 2px;
    }

    .tag-main-missing {
        display: inline-block;
        background: #fee2e2;
        color: #991b1b;
        border: 1px solid #fca5a5;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 700;
        margin: 2px;
    }
    .tag-sec-missing {
        display: inline-block;
        background: #ffedd5;
        color: #c2410c;
        border: 1px solid #fed7aa;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        margin: 2px;
    }
    .tag-pantry-missing {
        display: inline-block;
        background: #f5f5f4;
        color: #78716c;
        border: 1px solid #e7e5e4;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        margin: 2px;
    }

    .section-label {
        font-size: 11px;
        font-weight: 700;
        color: #78716c;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 10px;
        margin-bottom: 4px;
    }

    /* App header */
    .app-header {
        text-align: center;
        padding: 16px 0 10px 0;
    }
    .app-header h1 {
        font-size: 28px;
        font-weight: 800;
        color: #1c1917;
        margin-bottom: 2px;
    }
    .app-header p {
        font-size: 14px;
        color: #78716c;
        margin-top: 0;
    }

    /* Detail page */
    .detail-header {
        font-size: 26px;
        font-weight: 800;
        color: #1c1917;
        margin-bottom: 6px;
    }

    .instruction-step {
        background: #fafaf9;
        border-left: 3px solid #d97706;
        padding: 12px 16px;
        margin-bottom: 10px;
        border-radius: 0 8px 8px 0;
        font-size: 14px;
        color: #292524;
        line-height: 1.5;
    }

    .step-number {
        font-weight: 700;
        color: #d97706;
        margin-right: 6px;
    }

    /* Notice box */
    .pantry-alert {
        background: #fffbeb;
        border: 1px solid #fde68a;
        color: #92400e;
        padding: 12px 16px;
        border-radius: 8px;
        font-size: 13px;
        margin-bottom: 16px;
    }

    .empty-state {
        text-align: center;
        padding: 50px 20px;
        color: #a8a29e;
    }
    .empty-state .icon {
        font-size: 44px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ─── Session State ───────────────────────────────────────────────────

if "view_recipe_id" not in st.session_state:
    st.session_state.view_recipe_id = None
if "results" not in st.session_state:
    st.session_state.results = None
if "selected_ingredients" not in st.session_state:
    st.session_state.selected_ingredients = []


# ─── MongoDB Connection Check ────────────────────────────────────────

if not check_connection():
    st.error(
        "**Could not connect to MongoDB.**\n\n"
        "Make sure MongoDB is running and your `.env` file has the correct `MONGODB_URI`.\n\n"
        "Default: `mongodb://localhost:27017`"
    )
    st.stop()


# ─── Helper Functions ────────────────────────────────────────────────

def get_score_badge_html(score, confidence):
    """Returns styled HTML score badge."""
    if confidence == "High":
        css_class = "badge-score-high"
    elif confidence == "Medium":
        css_class = "badge-score-med"
    else:
        css_class = "badge-score-low"
    return f'<span class="{css_class}">Score: {score}% ({confidence})</span>'


def render_recipe_card(result, index):
    """Renders a single recipe card with categorized ingredient badges."""
    recipe = result["recipe"]
    emoji = recipe.get("image", "🍽️")
    difficulty = recipe.get("difficulty", "Unknown")
    category = recipe.get("category", "")
    cooking_time = recipe.get("cooking_time", "N/A")

    score_badge = get_score_badge_html(result["final_score"], result["confidence"])
    match_badge = f'<span class="badge-match">Match: {result["match_percentage"]}%</span>'

    # Build "You Have" tags
    have_tags = []
    for ing in result.get("matched_main", []):
        have_tags.append(f'<span class="tag-main-have">🥩 {ing}</span>')
    for ing in result.get("matched_secondary", []):
        have_tags.append(f'<span class="tag-sec-have">🥕 {ing}</span>')
    for ing in result.get("matched_pantry", []):
        have_tags.append(f'<span class="tag-pantry-have">🧂 {ing}</span>')
    have_html = "".join(have_tags) if have_tags else '<span style="font-size:11px;color:#a8a29e;">None</span>'

    # Build "You Need" tags
    need_tags = []
    for ing in result.get("missing_main", []):
        need_tags.append(f'<span class="tag-main-missing">⚠️ Main: {ing}</span>')
    for ing in result.get("missing_secondary", []):
        need_tags.append(f'<span class="tag-sec-missing">🥕 {ing}</span>')
    for ing in result.get("missing_pantry", []):
        need_tags.append(f'<span class="tag-pantry-missing">🧂 {ing}</span>')
    need_html = "".join(need_tags) if need_tags else '<span style="font-size:11px;color:#16a34a;font-weight:600;">✓ Ready to cook!</span>'

    st.markdown(f"""
    <div class="recipe-card">
        <div class="card-image">{emoji}</div>
        <div class="card-title">{recipe['name']}</div>
        <div class="card-desc">{recipe.get('description', '')}</div>
        <div style="margin-bottom: 6px;">
            {score_badge}
            {match_badge}
        </div>
        <div>
            <span class="info-badge">⏱ {cooking_time}</span>
            <span class="info-badge">📊 {difficulty}</span>
            <span class="info-badge">📁 {category}</span>
        </div>
        <div class="section-label">You Have</div>
        <div>{have_html}</div>
        <div class="section-label">You Need</div>
        <div>{need_html}</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("View Recipe →", key=f"view_{index}", use_container_width=True):
        st.session_state.view_recipe_id = recipe["_id"]
        st.rerun()


def render_recipe_detail(recipe_id):
    """Renders the full recipe detail page with categorized ingredients."""
    recipe = get_recipe_by_id(recipe_id)

    if not recipe:
        st.error("Recipe not found.")
        if st.button("← Back to Recommendations"):
            st.session_state.view_recipe_id = None
            st.rerun()
        return

    if st.button("← Back to Recommendations"):
        st.session_state.view_recipe_id = None
        st.rerun()

    emoji = recipe.get("image", "🍽️")
    st.markdown(f"""
    <div style="text-align: center; padding: 16px 0;">
        <div style="font-size: 56px;">{emoji}</div>
    </div>
    <div class="detail-header">{recipe['name']}</div>
    <p style="color: #78716c; font-size: 14px; margin-bottom: 12px;">{recipe.get('description', '')}</p>
    <div style="margin-bottom: 20px;">
        <span class="info-badge">⏱ Time: {recipe.get('cooking_time', 'N/A')}</span>
        <span class="info-badge">📊 Difficulty: {recipe.get('difficulty', 'N/A')}</span>
        <span class="info-badge">📁 Category: {recipe.get('category', 'N/A')}</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Get details for this recipe's ingredients to categorize them
    recipe_ings = recipe.get("ingredients", [])
    details = get_ingredient_details(recipe_ings)

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("### 🛒 Ingredients Breakdown")

        mains = [i for i in recipe_ings if details.get(i, {}).get("type") == "MAIN"]
        secs = [i for i in recipe_ings if details.get(i, {}).get("type") == "SECONDARY"]
        pantries = [i for i in recipe_ings if details.get(i, {}).get("type") == "PANTRY"]

        if mains:
            st.markdown("**🥩 Main Ingredients:**")
            for ing in mains:
                st.markdown(f"- **{ing}**")

        if secs:
            st.markdown("**🥕 Vegetables & Staples:**")
            for ing in secs:
                st.markdown(f"- {ing}")

        if pantries:
            st.markdown("**🧂 Pantry & Seasoning:**")
            for ing in pantries:
                st.markdown(f"- {ing}")

    with col2:
        st.markdown("### 📝 Step-by-Step Instructions")
        for i, step in enumerate(recipe.get("instructions", []), 1):
            st.markdown(f"""
            <div class="instruction-step">
                <span class="step-number">Step {i}:</span> {step}
            </div>
            """, unsafe_allow_html=True)


# ─── Sidebar — 3-Tier Ingredient Selection ───────────────────────────

with st.sidebar:
    st.markdown("## 🛒 Select Ingredients")
    st.markdown("Choose what you have in your kitchen:")
    st.markdown("---")

    grouped = get_ingredients_by_type()

    if not grouped:
        st.warning("No ingredients found in MongoDB. Run `python seed.py` first.")
        st.stop()

    tier_order = ["MAIN", "SECONDARY", "PANTRY"]
    tier_meta = {
        "MAIN": {
            "title": "🥩 1. Main Ingredients",
            "desc": "Proteins & dish foundations (High weight)",
        },
        "SECONDARY": {
            "title": "🥕 2. Vegetables & Staples",
            "desc": "Identifying ingredients (Medium weight)",
        },
        "PANTRY": {
            "title": "🧂 3. Pantry Basics",
            "desc": "Spices, aromatics & oils (Low weight)",
        },
    }

    all_options = []
    for t in tier_order:
        if t in grouped:
            for ing in sorted(grouped[t], key=lambda x: -x.get("priority", 1)):
                all_options.append(ing["name"])

    # Searchable multiselect
    selected = st.multiselect(
        "Search & select ingredients",
        options=all_options,
        default=st.session_state.selected_ingredients,
        key="ingredient_select",
        placeholder="Type ingredient (e.g. Chicken, Onion, Salt)...",
    )
    st.session_state.selected_ingredients = selected

    if selected:
        # Show breakdown of selected ingredients
        sel_details = get_ingredient_details(selected)
        m_count = sum(1 for i in selected if sel_details.get(i, {}).get("type") == "MAIN")
        s_count = sum(1 for i in selected if sel_details.get(i, {}).get("type") == "SECONDARY")
        p_count = sum(1 for i in selected if sel_details.get(i, {}).get("type") == "PANTRY")

        st.markdown(
            f"<div style='font-size:12px;color:#57534e;margin:6px 0;'>"
            f"Selected: <strong>{len(selected)}</strong> "
            f"(🥩 {m_count} Main | 🥕 {s_count} Veg | 🧂 {p_count} Pantry)</div>",
            unsafe_allow_html=True,
        )

    # Browse by Category Expanders
    st.markdown("---")
    st.markdown("**Browse by Cooking Tier:**")
    for t in tier_order:
        if t in grouped:
            meta = tier_meta.get(t, {"title": t, "desc": ""})
            with st.expander(meta["title"], expanded=False):
                st.caption(meta["desc"])
                for ing in sorted(grouped[t], key=lambda x: (-x.get("priority", 1), x["name"])):
                    prio = ing.get("priority", 1)
                    st.markdown(f"• **{ing['name']}** *(Priority: {prio})*")

    st.markdown("---")

    # Find Recipes button
    find_clicked = st.button(
        "🔍 Find Recipes",
        use_container_width=True,
        type="primary",
        disabled=len(selected) == 0,
    )

    if find_clicked:
        st.session_state.view_recipe_id = None
        with st.spinner("Calculating culinary relevance..."):
            results = score_recipes(selected)
            st.session_state.results = results


# ─── Main Area ───────────────────────────────────────────────────────

if st.session_state.view_recipe_id:
    render_recipe_detail(st.session_state.view_recipe_id)

elif st.session_state.results is not None:
    results = st.session_state.results

    st.markdown(f"""
    <div class="app-header">
        <h1>👨‍🍳 Recipe Recommendations</h1>
        <p>Found <strong>{len(results)}</strong> recipes matching your ingredients</p>
    </div>
    """, unsafe_allow_html=True)

    # Pantry-only warning if applicable
    if results and results[0].get("is_pantry_only", False):
        st.markdown("""
        <div class="pantry-alert">
            💡 <strong>Pantry-Only Query:</strong> You have only selected common pantry basics (spices, salt, oil).
            Add a <strong>Main Ingredient</strong> (e.g. Chicken, Paneer, Egg, Mushroom) or <strong>Secondary Vegetables</strong> for high-confidence recipe matches.
        </div>
        """, unsafe_allow_html=True)

    if not results:
        st.markdown("""
        <div class="empty-state">
            <div class="icon">🍳</div>
            <h3>No matching recipes found</h3>
            <p>Try selecting different or more ingredients from the sidebar.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        cols = st.columns(3)
        for i, result in enumerate(results):
            with cols[i % 3]:
                render_recipe_card(result, i)

else:
    st.markdown("""
    <div class="app-header">
        <h1>👨‍🍳 AI Chef — Smart Recipe Recommendations</h1>
        <p>Real cooking logic: recipes are scored based on ingredient importance, not just ingredient counts</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="recipe-card" style="text-align: center;">
            <div style="font-size: 36px; margin-bottom: 8px;">🥩</div>
            <div class="card-title">1. Main Ingredients</div>
            <div class="card-desc">Proteins & foundations (Chicken, Paneer, Mushroom) define what the dish is</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="recipe-card" style="text-align: center;">
            <div style="font-size: 36px; margin-bottom: 8px;">🥕</div>
            <div class="card-title">2. Vegetables & Staples</div>
            <div class="card-desc">Secondary ingredients (Potato, Onion, Tomato, Rice) help identify specific recipes</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="recipe-card" style="text-align: center;">
            <div style="font-size: 36px; margin-bottom: 8px;">🧂</div>
            <div class="card-title">3. Pantry Basics</div>
            <div class="card-desc">Spices, aromatics & oil won't artificially inflate recipe rankings</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")
    st.markdown("""
    <div class="empty-state" style="padding: 24px 20px;">
        <p>👈 Select your ingredients in the sidebar to get culinary-ranked recipe recommendations</p>
    </div>
    """, unsafe_allow_html=True)
