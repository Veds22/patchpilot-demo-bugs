from tags import add_tag


def test_fresh_list_each_call():
    assert add_tag("a") == ["a"]
    assert add_tag("b") == ["b"]


def test_does_not_mutate_input():
    existing = ["x"]
    assert add_tag("y", existing) == ["x", "y"]
    assert existing == ["x"]
