"""Database connection and table models."""

from datetime import date
from decimal import Decimal

from sqlalchemy import Numeric, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

from app.config import settings

engine = create_engine(settings.database_url)

# Usage: `with SessionLocal() as session: ...`
SessionLocal = sessionmaker(engine)


class Base(DeclarativeBase):
    pass


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_name: Mapped[str]
    customer_email: Mapped[str] = mapped_column(index=True)
    item: Mapped[str]
    total: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    status: Mapped[str]  # processing, shipped, delivered, cancelled or returned
    order_date: Mapped[date]
    tracking_number: Mapped[str | None]
