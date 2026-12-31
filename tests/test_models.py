import pytest
from app.models import Order


def test_order_total():
    order = Order("Toast", 2, 2.50)
    assert order.total() == 5.0


def test_order_to_dict():
    order = Order("Coffee", 1, 2.80)
    assert order.to_dict() == {
        "item": "Coffee",
        "quantity": 1,
        "price": 2.80
    }


def test_invalid_quantity():
    with pytest.raises(ValueError):
        Order("Toast", 0, 2.50)

    with pytest.raises(ValueError):
        Order("Toast", -1, 2.50)