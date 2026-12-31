import pytest
from app.models import Order
from app.store import RecordStore


def test_add_and_find():
    store = RecordStore()

    order = Order("Toast", 2, 2.50)
    store.add(order)
    store.add(Order("Coffee", 1, 2.80))

    assert store.by_item("Toast") == [order]


def test_load_and_save(tmp_path):
    path = tmp_path / "records.csv"

    store = RecordStore()
    store.add(Order("Coffee", 2, 2.80))
    store.save(path)

    new_store = RecordStore()
    new_store.load(path)

    orders = new_store.by_item("Coffee")

    assert len(orders) == 1
    assert orders[0].to_dict() == {
        "item": "Coffee",
        "quantity": 2,
        "price": 2.80
    }


def test_invalid_record():
    store = RecordStore()

    with pytest.raises(ValueError):
        store.add("invalid record")