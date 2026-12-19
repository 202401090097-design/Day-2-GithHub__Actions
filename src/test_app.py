from app import addition3


def test_add():
    assert addition3(1, 2, 3) == 6
    assert addition3(-1, -2, -3) == -6
    assert addition3(0, 0, 0) == 0
