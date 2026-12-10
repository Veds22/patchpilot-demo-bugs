from rounding import round_half


def test_rounds_half_up():
    assert round_half(2.5) == 3


def test_rounds_half_to_even():
    assert round_half(2.5) == 2
