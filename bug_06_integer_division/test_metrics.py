from metrics import percent


def test_quarter():
    assert percent(1, 4) == 25.0


def test_third_rounds():
    assert percent(1, 3) == 33.3


def test_zero_whole():
    assert percent(5, 0) == 0.0


def test_full():
    assert percent(4, 4) == 100.0
