"""Order lookups that the language model can call as tools."""


def get_order_status(order_id: int) -> dict | None:
    """Return the status, item, date and tracking number of an order, or None if not found."""
    # TODO: look up the Order with app.db.SessionLocal and return plain, JSON-friendly values.
    # TODO: verify the customer owns the order before revealing anything about it.
    raise NotImplementedError


def list_customer_orders(email: str) -> list[dict]:
    """Return a customer's orders, newest first; empty if there are none."""
    # TODO: query orders by customer_email.
    # TODO: take the email from a verified login, never from what the model or user typed.
    raise NotImplementedError


# TODO: describe each function (name, purpose, parameters) in your LLM provider's tool format.
