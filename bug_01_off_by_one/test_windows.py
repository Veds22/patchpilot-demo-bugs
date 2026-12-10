from windows import moving_sum


def test_basic():
    assert moving_sum([1, 2, 3, 4], 2) == [3, 5, 7]


def test_window_equals_length():
    assert moving_sum([1, 2, 3], 3) == [6]
