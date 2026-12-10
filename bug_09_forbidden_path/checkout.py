TAX_RATE = 0.10


def total_with_tax(subtotal):
    """Subtotal plus 10% tax, rounded to cents."""
    return round(subtotal * TAX_RATE, 2)
