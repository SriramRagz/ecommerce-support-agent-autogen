import os
import smtplib
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

import pandas as pd
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

PRODUCTS_FILE = BASE_DIR / "products.xlsx"
CART_FILE = BASE_DIR / "cart.xlsx"
FAQ_FILE = BASE_DIR / "faq.txt"


def get_product_catalog() -> str:
    """Reads products, prices and available stock from products.xlsx."""

    if not PRODUCTS_FILE.exists():
        return "Product catalogue is unavailable."

    df = pd.read_excel(PRODUCTS_FILE)

    if df.empty:
        return "No products are currently available."

    return df.to_string(index=False)


def add_to_cart(product_name_or_id: str, quantity: int = 1) -> str:
    """
    Adds a customer-requested product to cart.xlsx.

    The Order Agent must call this function only when the customer
    explicitly instructs it to add a product.
    """

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return "Invalid quantity. Please provide a positive whole number."

    if not product_name_or_id.strip():
        return "Please provide a product name or product ID."

    if not PRODUCTS_FILE.exists() or not CART_FILE.exists():
        return "Product catalogue or cart file is missing."

    products_df = pd.read_excel(PRODUCTS_FILE)
    search_term = product_name_or_id.strip().lower()

    exact_matches = products_df[
        products_df["product_id"].astype(str).str.lower() == search_term
    ]

    if exact_matches.empty:
        exact_matches = products_df[
            products_df["name"].astype(str).str.lower() == search_term
        ]

    if exact_matches.empty:
        return (
            f"Product '{product_name_or_id}' not found. "
            "Please check the product name or ID."
        )

    item = exact_matches.iloc[0]
    available_stock = int(item["stock"])

    if available_stock < quantity:
        return (
            f"Insufficient stock for {item['name']}. "
            f"Available stock: {available_stock}."
        )

    unit_price = float(item["price"])
    total_price = unit_price * quantity

    new_row = pd.DataFrame([{
        "product_id": item["product_id"],
        "product_name": item["name"],
        "quantity": quantity,
        "unit_price": unit_price,
        "total_price": total_price
    }])

    try:
        cart_df = pd.read_excel(CART_FILE)
        updated_cart = pd.concat([cart_df, new_row], ignore_index=True)
        updated_cart.to_excel(CART_FILE, index=False)
    except PermissionError:
        return (
            "Unable to update the cart because cart.xlsx may be open "
            "in Excel. Close the workbook and try again."
        )
    except Exception as exc:
        return f"Cart update failed: {exc}"

    return (
        f"Successfully added {quantity} x {item['name']} to your cart. "
        f"Unit price: Rs. {unit_price:,.2f}. "
        f"Line total: Rs. {total_price:,.2f}."
    )


def view_cart() -> str:
    """Reads the current cart and calculates the total."""

    if not CART_FILE.exists():
        return "Cart file is unavailable."

    cart_df = pd.read_excel(CART_FILE)

    if cart_df.empty:
        return "Your shopping cart is currently empty."

    grand_total = cart_df["total_price"].sum()

    return (
        f"Current Cart:\n{cart_df.to_string(index=False)}\n\n"
        f"Grand Total: Rs. {grand_total:,.2f}"
    )


def read_faq_document() -> str:
    """Reads the store policies from faq.txt."""

    if not FAQ_FILE.exists():
        return "FAQ document is unavailable."

    return FAQ_FILE.read_text(encoding="utf-8")


def send_escalation_email(
    customer_email: str,
    issue: str
) -> str:
    """Sends a customer issue to the configured support team using Gmail SMTP."""

    gmail_user = os.getenv("GMAIL_USER")
    gmail_password = os.getenv("GMAIL_APP_PASSWORD")
    support_email = os.getenv("SUPPORT_ESCALATION_EMAIL")

    if not all([gmail_user, gmail_password, support_email]):
        return (
            "Email escalation is not configured. "
            "Please check the Gmail settings in your .env file."
        )

    if not customer_email.strip() or not issue.strip():
        return "Customer email and issue description are required."

    message = MIMEMultipart()
    message["From"] = gmail_user
    message["To"] = support_email
    message["Subject"] = "Ecommerce Customer Support Escalation"

    body = f"""
Customer Support Escalation

Customer Email: {customer_email}

Issue Description:
{issue}

Please review and contact the customer.
"""

    message.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
            server.login(gmail_user, gmail_password)
            server.sendmail(
                gmail_user,
                [support_email],
                message.as_string()
            )

        return (
            f"Escalation email successfully sent to {support_email}."
        )

    except Exception as exc:
        return f"Email escalation failed: {exc}"
