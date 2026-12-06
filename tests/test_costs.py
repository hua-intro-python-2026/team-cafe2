from app.costs import order_total


def test_order_total_without_discount():
    assert order_total(3.00, 2, False) == 6.00


def test_order_total_with_student_discount():
    assert order_total(3.00, 2, True) == 4.80


def test_order_total_with_rounding():
    assert order_total(3.33, 2, True) == 5.33


def test_order_total_with_zero_quantity():
    assert order_total(3.00, 0, False) == 0.00