import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

products_data = [
    {
        "product_id": "P001",
        "name": "Wireless Noise-Cancelling Headphones",
        "category": "Audio",
        "price": 4999,
        "stock": 15,
        "description": "Over-ear Bluetooth 5.3 headphones with 30-hour battery"
    },
    {
        "product_id": "P002",
        "name": "Mechanical Gaming Keyboard",
        "category": "Peripherals",
        "price": 3499,
        "stock": 20,
        "description": "RGB backlit tactile mechanical keyboard with USB-C"
    },
    {
        "product_id": "P003",
        "name": "Ergonomic Wireless Mouse",
        "category": "Peripherals",
        "price": 1299,
        "stock": 35,
        "description": "Silent click 2.4GHz and Bluetooth rechargeable mouse"
    },
    {
        "product_id": "P004",
        "name": "27-Inch 4K IPS Monitor",
        "category": "Displays",
        "price": 22500,
        "stock": 8,
        "description": "UHD monitor with HDR10 and USB-C display input"
    },
    {
        "product_id": "P005",
        "name": "65W GaN Fast Charger",
        "category": "Accessories",
        "price": 1899,
        "stock": 50,
        "description": "Dual USB-C + USB-A fast wall adapter for laptops and phones"
    },
    {
        "product_id": "P006",
        "name": "1TB NVMe Portable SSD",
        "category": "Storage",
        "price": 6799,
        "stock": 18,
        "description": "USB 3.2 Gen 2 rugged external SSD up to 1050MB/s"
    },
    {
        "product_id": "P007",
        "name": "Aluminum Laptop Stand",
        "category": "Accessories",
        "price": 1499,
        "stock": 25,
        "description": "Adjustable foldable stand compatible with 13 to 16-inch laptops"
    },
    {
        "product_id": "P008",
        "name": "1080p Full HD Webcam",
        "category": "Peripherals",
        "price": 2499,
        "stock": 12,
        "description": "Auto light correction webcam with built-in dual mic"
    },
    {
        "product_id": "P009",
        "name": "Smart Fitness Band",
        "category": "Wearables",
        "price": 2999,
        "stock": 30,
        "description": "AMOLED display, SpO2 tracking, 14-day battery life"
    },
    {
        "product_id": "P010",
        "name": "USB-C 7-in-1 Hub",
        "category": "Accessories",
        "price": 2199,
        "stock": 22,
        "description": "HDMI 4K, 100W PD pass-through, SD card reader, 3x USB 3.0"
    }
]

faq_text = """RETURN & REFUND POLICY:
- Customers can return any unopened product within 7 days of delivery for a full refund.
- Defective or damaged items are eligible for free replacement within 10 days.
- Refunds are processed back to the original payment method within 5-7 business days.

SHIPPING POLICY:
- Standard delivery takes 2-4 business days across metro cities and 4-6 days elsewhere.
- Free shipping on all orders above Rs. 999.
"""

def main():
    products_file = BASE_DIR / "products.xlsx"
    cart_file = BASE_DIR / "cart.xlsx"
    faq_file = BASE_DIR / "faq.txt"

    pd.DataFrame(products_data).to_excel(products_file, index=False)

    cart_columns = [
        "product_id",
        "product_name",
        "quantity",
        "unit_price",
        "total_price"
    ]

    # Create an empty cart only if it does not already exist.
    # This prevents accidental deletion of customer cart data on reruns.
    if not cart_file.exists():
        pd.DataFrame(columns=cart_columns).to_excel(
            cart_file, index=False
        )

    faq_file.write_text(faq_text, encoding="utf-8")

    print("Ecommerce Support Agent data initialized successfully!")
    print(f"Products created: {len(products_data)}")
    print(f"Product catalogue: {products_file}")
    print(f"Shopping cart: {cart_file}")
    print(f"FAQ document: {faq_file}")

if __name__ == "__main__":
    main()
