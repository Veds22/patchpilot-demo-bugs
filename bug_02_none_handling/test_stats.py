from stats import average


def test_basic():
    assert average([2, 4]) == 3


def test_empty():
    assert average([]) == 0.0


def test_ignores_none():
    assert average([1, None, 3]) == 2.0
