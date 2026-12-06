def order_total(price, quantity, is_student):
    """Calculate the order total.

    Students receive a 20% discount.
    The final amount is rounded to two decimal places.
    """
    total = price * quantity

    if is_student:
        total = total * 0.80

    return round(total, 2)