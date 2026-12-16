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

    

def save_records(records, path):
    """Write records to a CSV file and return the number of records written."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["item", "quantity", "price"])
        writer.writeheader()

        for record in records:
            writer.writerow(record)

    return len(records)
