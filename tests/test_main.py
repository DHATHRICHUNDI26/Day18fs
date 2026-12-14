from app.main import add_numbers


def test_add_numbers():
    assert add_numbers(10, 20) == 30


def test_add_numbers_with_negative_values():
    assert add_numbers(-5, 3) == -2