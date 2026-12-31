class Order:
    """Represents a cafeteria order."""

    def __init__(self, item, quantity, price):
        """Initialize an order and validate its values."""
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self.item = item
        self.quantity = quantity
        self.price = price

    def __repr__(self):
        """Return a readable representation of the order."""
        return f"Order({self.item!r}, {self.quantity}, {self.price})"

    def to_dict(self):
        """Return the order as a dictionary."""
        return {
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price
        }

    def total(self):
        """Return the total cost of the order."""
        return self.quantity * self.price