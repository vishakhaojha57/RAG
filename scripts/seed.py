"""Create the orders table and add 10 fake orders. Run: python -m scripts.seed"""

from datetime import date
from decimal import Decimal

from sqlalchemy import select

from app.db import Base, Order, SessionLocal, engine

# name, email, item, total, status, order date, tracking number
ORDERS = [
    ("Asha Rao", "asha@example.com", "Ceramic Mug Set", "24.99", "delivered", date(2026, 12, 1), "TRK100001"),
    ("Asha Rao", "asha@example.com", "Linen Tablecloth", "39.50", "shipped", date(2026, 12, 26), "TRK100002"),
    ("Ben Carter", "ben@example.com", "Desk Lamp", "45.00", "processing", date(2026, 12, 29), None),
    ("Chloe Martin", "chloe@example.com", "Wool Blanket", "79.00", "delivered", date(2026, 11, 18), "TRK100003"),
    ("Diego Lopez", "diego@example.com", "Water Bottle", "18.75", "cancelled", date(2026, 12, 10), None),
    ("Emma Wilson", "emma@example.com", "Canvas Backpack", "64.00", "shipped", date(2026, 12, 27), "TRK100004"),
    ("Farid Khan", "farid@example.com", "Scented Candle", "15.25", "returned", date(2026, 11, 25), "TRK100005"),
    ("Grace Lee", "grace@example.com", "Notebook Pack", "12.00", "delivered", date(2026, 12, 14), "TRK100006"),
    ("Hugo Silva", "hugo@example.com", "Wall Clock", "32.40", "processing", date(2026, 12, 30), None),
    ("Ben Carter", "ben@example.com", "Coffee Grinder", "89.99", "delivered", date(2026, 12, 5), "TRK100007"),
]


def main() -> None:
    Base.metadata.create_all(engine)
    with SessionLocal() as session:
        if session.scalar(select(Order.id).limit(1)) is not None:
            print("Orders already exist, nothing added.")
            return
        session.add_all(
            Order(
                customer_name=name,
                customer_email=email,
                item=item,
                total=Decimal(total),
                status=status,
                order_date=order_date,
                tracking_number=tracking,
            )
            for name, email, item, total, status, order_date, tracking in ORDERS
        )
        session.commit()
    print(f"Added {len(ORDERS)} orders.")


if __name__ == "__main__":
    main()
