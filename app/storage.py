"""Load and save the team's records in data/records.csv."""

import csv

def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""
    records = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["quantity"] = int(row["quantity"])
                row["price"] = float(row["price"])
                records.append(row)
            except ValueError:
                continue

    return records

    