from app.filters import orders_of
from app.records import SAMPLE


def test_orders_of_toast():
    assert orders_of(SAMPLE, "Toast") == [
        {"item": "Toast", "quantity": 2, "price": 2.50},
        {"item": "Toast", "quantity": 1, "price": 2.50},
    ]


def test_orders_of_coffee():
    assert orders_of(SAMPLE, "Coffee") == [
        {"item": "Coffee", "quantity": 1, "price": 2.80},
    ]


def test_orders_of_missing_item():
    assert orders_of(SAMPLE, "Pizza") == []