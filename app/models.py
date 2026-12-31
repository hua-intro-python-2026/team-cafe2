class Order:
    """Represents a cafeteria order."""

    def __init__(self, item, quantity, price):
        """Initialize an order and validate its values."""
        ...

    def __repr__(self):
        """Return a readable representation of the order."""
        ...

    def to_dict(self):
        """Return the order as a dictionary."""
        ...

    def total(self):
        """Return the total cost of the order."""
        ...