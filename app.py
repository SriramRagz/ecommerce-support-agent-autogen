import pandas as pd
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Ecommerce Support Agent",
    page_icon="🛒",
    layout="wide",
)

st.title("Ecommerce Support Agent")
st.caption("AI-powered product discovery, shopping cart and customer support")

col1, col2 = st.columns([1.2, 1])

with col1:
    st.subheader("Customer Chat")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input(
        "Ask about products, your cart, policies or request escalation..."
    ):
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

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
                        "Unable to connect to the support server. "
                        f"Please check that the API is running. Details: {error}"
                    )

                st.markdown(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        st.rerun()

with col2:
    st.subheader("Live Shopping Cart")

    try:
        cart_response = requests.get(
            f"{API_URL}/cart",
            timeout=10,
        )
        cart_response.raise_for_status()
        cart_data = cart_response.json()

        if cart_data:
            cart_df = pd.DataFrame(cart_data)
            st.dataframe(cart_df, use_container_width=True)

            cart_total = cart_df["total_price"].sum()
            st.metric(
                "Cart Total (Rs.)",
                f"Rs. {cart_total:,.2f}",
            )
        else:
            st.info("Your shopping cart is currently empty.")

    except requests.RequestException:
        st.warning("Cart data unavailable. Please check the API server.")

    st.divider()

    st.subheader("Product Catalogue")

    try:
        products_response = requests.get(
            f"{API_URL}/products",
            timeout=10,
        )
        products_response.raise_for_status()
        products_data = products_response.json()

        products_df = pd.DataFrame(products_data)

        st.dataframe(
            products_df[["product_id", "name", "price", "stock"]],
            use_container_width=True,
            hide_index=True,
        )

    except requests.RequestException:
        st.warning("Product catalogue unavailable. Please check the API server.")
