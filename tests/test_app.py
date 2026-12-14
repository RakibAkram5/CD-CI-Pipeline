from app import greet, add


def test_greet():
    assert greet("GitHub") == "Hello, GitHub!"


def test_add():
    assert add(10, 20) == 30


def test_add_negative():
    assert add(-5, 10) == 5
