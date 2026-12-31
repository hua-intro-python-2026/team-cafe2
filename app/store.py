from app.models import Order
from app.storage import load_records, save_records


class RecordStore:
    """Stores and manages cafeteria orders."""

    def __init__(self):
        """Initialize the record store."""
        self._records = []

    def load(self, path):
        """Load orders from a CSV file."""
        ...

    def add(self, record):
        """Add an order to the store."""
        ...

    def by_item(self, item):
        """Return orders matching the given item."""
        ...

    def save(self, path):
        """Save orders to a CSV file."""
        ...