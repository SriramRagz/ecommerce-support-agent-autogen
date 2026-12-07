
import html
import textwrap

import pandas as pd
import requests
import streamlit as st


# ============================================================
# CONFIGURATION
# ============================================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="NovaTech | Premium Ecommerce",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# PREMIUM NOVATECH THEME
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --ink: #202020;
    --charcoal: #171717;
    --gold: #B58B3B;
    --gold-light: #F3D58A;
    --gold-pale: #FBF5E8;
    --ivory: #F8F7F3;
    --white: #FFFFFF;
    --muted: #625E56;
    --border: #E8E2D7;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

.stApp {
    background: var(--ivory) !important;
    color: var(--ink) !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* HEADER */

.nova-header {
    background: var(--charcoal);
    padding: 20px 26px;
    border-radius: 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 22px;
}

.nova-brand {
    color: var(--gold-light);
    font-size: 1.5rem;
    font-weight: 800;
    letter-spacing: 2px;
}

.nova-brand span {
    color: #FFFFFF;
}

.nova-header-note {
    color: #E5E0D6;
    font-size: .84rem;
}

/* HERO */

.nova-hero {
    background: linear-gradient(115deg, #171717, #393126);
    border: 1px solid #5C4B2D;
    border-radius: 19px;
    padding: 30px;
    margin-bottom: 26px;
}

.nova-kicker {
    color: var(--gold-light);
    font-size: .75rem;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.nova-hero h1 {
    color: #FFFFFF !important;
    font-size: clamp(1.8rem, 3vw, 2.6rem);
    font-weight: 800;
    margin: 10px 0;
    line-height: 1.2;
}

.nova-hero p {
    color: #E9E3D8 !important;
    font-size: .98rem;
    margin: 0;
}

/* SECTION HEADINGS */

.section-title {
    color: #202020 !important;
    font-size: 1.15rem;
    font-weight: 800;
    margin-bottom: 3px;
}

.section-subtitle {
    color: #625E56 !important;
    font-size: .84rem;
    margin-bottom: 14px;
}

.nova-status {
    display: inline-block;
    background: #F3EBD8;
    color: #72551F !important;
    border: 1px solid #E6D5AE;
    padding: 6px 11px;
    border-radius: 20px;
    font-size: .76rem;
    font-weight: 700;
}

/* PRODUCT CARDS */

.product-card {
    background: #FFFFFF;
    border: 1px solid #E8E2D7;
    border-radius: 15px;
    padding: 15px;
    min-height: 158px;
    margin-bottom: 11px;
    box-shadow: 0 3px 12px rgba(30, 25, 15, .035);
}

.product-icon {
    background: #FBF5E8;
    border: 1px solid #EFE3C9;
    width: 42px;
    height: 42px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 12px;
    font-size: 1.3rem;
    margin-bottom: 11px;
}

.product-name {
    color: #202020 !important;
    font-size: .91rem;
    font-weight: 700;
    min-height: 40px;
}

.product-meta {
    color: #625E56 !important;
    font-size: .77rem;
    margin-top: 5px;
}

.product-price {
    color: #94702B !important;
    font-size: 1.08rem;
    font-weight: 800;
    margin-top: 9px;
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid #E8E2D7 !important;
    border-radius: 14px !important;
    padding: 13px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong {
    color: #202020 !important;
}

/* BUTTONS */

.stButton > button {
    background: #F0D18A !important;
    color: #272016 !important;
    border: 1px solid #C6A45D !important;
    border-radius: 10px !important;
    min-height: 44px;
    font-weight: 700 !important;
    box-shadow: none !important;
}

.stButton > button p,
.stButton > button span,
.stButton > button div {
    color: #272016 !important;
    font-weight: 700 !important;
}

.stButton > button:hover {
    background: #DDBB70 !important;
    color: #171717 !important;
    border-color: #A98237 !important;
}

.stButton > button:focus {
    box-shadow: 0 0 0 2px rgba(181, 139, 59, .2) !important;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
[data-testid="stChatInput"] textarea {
    background: #FFFFFF !important;
    color: #202020 !important;
    border: 1px solid #CFC8BA !important;
    border-radius: 10px !important;
    caret-color: #94702B !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder,
[data-testid="stChatInput"] textarea::placeholder {
    color: #716B60 !important;
    opacity: 1 !important;
}

.stTextInput label,
.stSelectbox label {
    color: #202020 !important;
    font-weight: 600 !important;
}

[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #CFC8BA !important;
    border-radius: 12px !important;
}

[data-testid="stChatInput"] button {
    background: #F0D18A !important;
    color: #202020 !important;
}

/* CATEGORY DROPDOWN */

[data-testid="stSelectbox"] > div > div {
    background: #FFFFFF !important;
    color: #202020 !important;
    border-color: #CFC8BA !important;
}

/* CART METRICS */

[data-testid="stMetric"] {
    background: #FBF5E8 !important;
    border: 1px solid #E6D5AE !important;
    border-radius: 14px !important;
    padding: 15px !important;
}

[data-testid="stMetricLabel"] {
    color: #554B38 !important;
}

[data-testid="stMetricValue"] {
    color: #876523 !important;
}

/* TABLE */

[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
    border: 1px solid #E8E2D7 !important;
    border-radius: 12px !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    background: #FFFFFF !important;
    border: 1px solid #E8E2D7 !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p {
    color: #202020 !important;
}

/* FOOTER */

.nova-footer {
    text-align: center;
    color: #625E56;
    font-size: .78rem;
    padding-top: 28px;
}

hr {
    border-color: #E1D9CA !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
/* Force all Streamlit buttons to use premium gold */

[data-testid="stButton"] button,
[data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-secondary"] {
    background-color: #F0D18A !important;
    background: #F0D18A !important;
    color: #272016 !important;
    border: 1px solid #B58B3B !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

[data-testid="stButton"] button *,
[data-testid="stBaseButton-primary"] *,
[data-testid="stBaseButton-secondary"] * {
    color: #272016 !important;
}

[data-testid="stButton"] button:hover,
[data-testid="stBaseButton-primary"]:hover,
[data-testid="stBaseButton-secondary"]:hover {
    background: #DDBB70 !important;
    border-color: #94702B !important;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# CATEGORY ICONS
# ============================================================

CATEGORY_ICONS = {
    "Audio": "🎧",
    "Peripherals": "⌨️",
    "Displays": "🖥️",
    "Accessories": "🔌",
    "Storage": "💾",
    "Wearables": "⌚",
}


# ============================================================
# API HELPERS
# ============================================================

def get_json(endpoint, timeout=10):
    response = requests.get(
        f"{API_URL}{endpoint}",
        timeout=timeout,
    )
    response.raise_for_status()
    return response.json()


def money(value):
    try:
        return f"₹{float(value):,.0f}"
    except (TypeError, ValueError):
        return "Price unavailable"


def load_data(endpoint):
    try:
        return get_json(endpoint), None
    except requests.RequestException as error:
        return [], str(error)


# ============================================================
# HEADER AND HERO
# ============================================================

st.markdown("""
<div class="nova-header">
    <div class="nova-brand">
        NOVA <span>TECH</span>
    </div>
    <div class="nova-header-note">
        PREMIUM TECHNOLOGY · SHOPPING · CUSTOMER CARE
    </div>
</div>

<div class="nova-hero">
    <div class="nova-kicker">
        THE NOVATECH EXPERIENCE
    </div>
    <h1>Technology. Elevated.</h1>
    <p>
        Discover the right technology, get intelligent shopping
        assistance and enjoy a seamless customer experience.
    </p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# LOAD LIVE DATA
# ============================================================

products_data, products_error = load_data("/products")
cart_data, cart_error = load_data("/cart")

products_df = pd.DataFrame(products_data)
cart_df = pd.DataFrame(cart_data)

if not cart_df.empty and "total_price" in cart_df.columns:
    cart_df["total_price"] = pd.to_numeric(
        cart_df["total_price"],
        errors="coerce",
    ).fillna(0)


# ============================================================
# BALANCED TWO-COLUMN LAYOUT
# ============================================================

chat_col, shop_col = st.columns(
    [1.08, 0.92],
    gap="large",
)


# ============================================================
# LEFT COLUMN - AI SHOPPING ASSISTANT
# ============================================================

with chat_col:

    st.markdown(
        '<div class="section-title">AI Shopping Assistant</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Product discovery, order assistance and customer support.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<span class="nova-status">● Assistant ready</span>',
        unsafe_allow_html=True,
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Welcome suggestions

    if not st.session_state.messages:

        st.markdown(
            "**Welcome to NovaTech. How may we assist you?**"
        )

        st.caption("Select a suggested question to get started.")

        suggestions = [
            "Show me available headphones.",
            "What is your return policy?",
            "I received a damaged product and need support.",
        ]

        for suggestion in suggestions:

            if st.button(
                suggestion,
                key=f"suggest_{suggestion}",
                width="stretch",
                type="primary",
            ):
                st.session_state.pending_prompt = suggestion
                st.rerun()

    # Display conversation history

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Customer chat input

    prompt = st.chat_input(
        "Ask about products, your cart, policies or support..."
    )

    if not prompt and st.session_state.get("pending_prompt"):
        prompt = st.session_state.pop("pending_prompt")

    # Process customer message

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Our support agents are working..."):

                try:

                    response = requests.post(
                        f"{API_URL}/chat",
                        json={"query": prompt},
                        timeout=120,
                    )

                    response.raise_for_status()

                    answer = response.json().get(
                        "response",
                        "No response received.",
                    )

                except requests.RequestException as error:

                    answer = (
                        "I couldn't connect to the support server. "
                        "Please check that the API is running. "
                        f"Details: {error}"
                    )

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
        })

        st.rerun()

    # Clear conversation

    if st.button(
        "Clear conversation",
        key="clear_chat",
        type="primary",
    ):
        st.session_state.messages = []
        st.session_state.pop("pending_prompt", None)
        st.rerun()


# ============================================================
# RIGHT COLUMN - CART AND PRODUCT CATALOGUE
# ============================================================

with shop_col:

    st.markdown(
        '<div class="section-title">Your Shopping Cart</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Your selected products and live order total.'
        '</div>',
        unsafe_allow_html=True,
    )

    # Cart display

    if cart_error:

        st.warning(
            "Cart data is unavailable. "
            "Check that the API server is running."
        )

    elif cart_df.empty:

        st.info(
            "Your cart is currently empty. "
            "Ask the assistant to add an item when you are ready."
        )

        st.metric(
            "Cart total",
            "₹0",
        )

    else:

        columns = [
            column
            for column in [
                "product_name",
                "quantity",
                "unit_price",
                "total_price",
            ]
            if column in cart_df.columns
        ]

        display_cart = cart_df[columns].copy()

        for column in ["unit_price", "total_price"]:

            if column in display_cart.columns:
                display_cart[column] = (
                    display_cart[column].apply(money)
                )

        st.dataframe(
            display_cart,
            width="stretch",
            hide_index=True,
        )

        total = (
            cart_df["total_price"].sum()
            if "total_price" in cart_df.columns
            else 0
        )

        st.metric(
            "Cart total",
            money(total),
        )

    st.markdown("---")

    # Catalogue heading

    st.markdown(
        '<div class="section-title">Explore the Collection</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Browse available products and discover your next upgrade.'
        '</div>',
        unsafe_allow_html=True,
    )

    if products_error:

        st.warning(
            "Product catalogue is unavailable. "
            "Check that the API server is running."
        )

    elif products_df.empty:

        st.info("No products are currently available.")

    else:

        # Product search

        search_text = st.text_input(
            "Search products",
            placeholder="Search product name or category...",
            label_visibility="collapsed",
        )

        # Category filter

        if "category" in products_df.columns:

            categories = (
                ["All categories"]
                + sorted(
                    products_df["category"]
                    .dropna()
                    .astype(str)
                    .unique()
                    .tolist()
                )
            )

            selected_category = st.selectbox(
                "Category",
                categories,
                label_visibility="collapsed",
            )

        else:

            selected_category = "All categories"

        filtered = products_df.copy()

        # Search filtering

        if search_text:

            searchable = filtered.astype(str).agg(
                " ".join,
                axis=1,
            )

            filtered = filtered[
                searchable.str.contains(
                    search_text,
                    case=False,
                    na=False,
                )
            ]

        # Category filtering

        if (
            selected_category != "All categories"
            and "category" in filtered.columns
        ):

            filtered = filtered[
                filtered["category"].astype(str)
                == selected_category
            ]

        st.caption(f"{len(filtered)} product(s) available")

        if filtered.empty:

            st.info("No matching products. Try another search.")

        else:

            rows = list(filtered.iterrows())

            for start in range(0, len(rows), 2):

                card_cols = st.columns(
                    2,
                    gap="small",
                )

                for card_col, (_, product) in zip(
                    card_cols,
                    rows[start:start + 2],
                ):

                    with card_col:

                        name = html.escape(
                            str(product.get("name", "Product"))
                        )

                        category = html.escape(
                            str(product.get("category", "Technology"))
                        )

                        icon = CATEGORY_ICONS.get(
                            str(product.get("category", "")),
                            "🛒",
                        )

                        price = money(product.get("price"))

                        stock = html.escape(
                            str(product.get("stock", "—"))
                        )

                        product_card_html = textwrap.dedent(f"""
                            <div class="product-card">
                                <div class="product-icon">{icon}</div>
                                <div class="product-name">{name}</div>
                                <div class="product-meta">{category} · Stock: {stock}</div>
                                <div class="product-price">{price}</div>
                            </div>
                        """)

                        st.markdown(
                            product_card_html,
                            unsafe_allow_html=True,
                        )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="nova-footer">
    NOVATECH · PREMIUM TECHNOLOGY EXPERIENCE
    <br>
    AI-assisted shopping and customer care
</div>
""", unsafe_allow_html=True)
