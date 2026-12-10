from pricing import apply_discount


def test_twenty_percent():
    assert apply_discount(100, 0.2) == 80.0


def test_no_discount():
    assert apply_discount(59.99, 0) == 59.99


def test_full_discount():
    assert apply_discount(10, 1) == 0.0
