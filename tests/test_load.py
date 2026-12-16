from app.storage import load_records


def test_load_records(tmp_path):
    path = tmp_path / "records.csv"
    path.write_text(
        "item,quantity,price\nToast,2,3.5\nCoffee,1,2.0\n",
        encoding="utf-8"
    )

    assert load_records(path) == [
        {"item": "Toast", "quantity": 2, "price": 3.5},
        {"item": "Coffee", "quantity": 1, "price": 2.0}
    ]


def test_load_empty_records(tmp_path):
    path = tmp_path / "records.csv"
    path.write_text(
        "item,quantity,price\n",
        encoding="utf-8"
    )

    assert load_records(path) == []


def test_bad_row_is_skipped(tmp_path):
    path = tmp_path / "records.csv"
    path.write_text(
        "item,quantity,price\nToast,2,3.5\nCoffee,two,2.0\n",
        encoding="utf-8"
    )

    assert load_records(path) == [
        {"item": "Toast", "quantity": 2, "price": 3.5}
    ]
