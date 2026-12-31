from app.models import Order
from app.storage import load_records, save_records


class RecordStore:
    """Stores and manages cafeteria orders."""

    def __init__(self):
        """Initialize the record store."""
        self.records = []

    def load(self, path):
        """Load orders from a CSV file."""
        self.records = []

        for record in load_records(path):
            self.add(Order(
                record["item"],
                record["quantity"],
                record["price"]
            ))

    def add(self, record):
        """Add an order to the store."""
        if not isinstance(record, Order):
            raise ValueError("Record must be an Order")

        self.records.append(record)

    def by_item(self, item):
        """Return orders matching the given item."""
        return [
            record for record in self.records
            if record.item == item
        ]

    def save(self, path):
        """Save orders to a CSV file."""
        records = [record.to_dict() for record in self.records]
        return save_records(records, path)