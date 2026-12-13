def revenue(orders):
    """Return the total revenue rounded to two decimal places."""
    total = 0
    for order in orders:
        total += order["quantity"] * order["price"]
    return round(total, 2)