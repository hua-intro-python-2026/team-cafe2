def orders_of(orders, item):
    """Return a list of orders matching the given item."""
    result = []
    for order in orders:
        if order["item"] == item:
            result.append(order)
    return result