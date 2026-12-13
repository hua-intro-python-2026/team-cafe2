from app.stats import revenue
from app.records import SAMPLE


def test_revenue_multiple_orders():
    assert revenue(SAMPLE) == 10.30


def test_revenue_single_order():
    orders = [{"item": "Toast", "quantity": 2, "price": 2.50}]
    assert revenue(orders) == 5.00


def test_revenue_empty_list():
    assert revenue([]) == 0.00
