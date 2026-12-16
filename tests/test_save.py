from app.storage import save_records


def test_save_records(tmp_path):
    path = tmp_path / "records.csv"
    records = [
        {"item": "Toast", "quantity": 2, "price": 3.5},
        {"item": "Coffee", "quantity": 1, "price": 2.0}
    ]

    assert save_records(records, path) == 2
    assert path.read_text(encoding="utf-8").splitlines() == [
        "item,quantity,price",
        "Toast,2,3.5",
        "Coffee,1,2.0"
    ]


def test_save_empty_records(tmp_path):
    path = tmp_path / "records.csv"

    assert save_records([], path) == 0
    assert path.read_text(encoding="utf-8").splitlines() == [
        "item,quantity,price"
    ]


def test_save_overwrites_file(tmp_path):
    path = tmp_path / "records.csv"
    path.write_text("old data", encoding="utf-8")

    records = [
        {"item": "Toast", "quantity": 2, "price": 3.5}
    ]

    assert save_records(records, path) == 1
    assert path.read_text(encoding="utf-8").splitlines() == [
        "item,quantity,price",
        "Toast,2,3.5"
    ]