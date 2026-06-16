from greet import greet


def test_greet_with_name():
    assert greet("Alice") == "Bonjour, Alice !"


def test_greet_with_monde():
    assert greet("monde") == "Bonjour, monde !"
