from prime_utils import is_prime

def test_negative():
    assert is_prime(-1) is False

def test_zero():
    assert is_prime(0) is False

def test_one():
    assert is_prime(1) is False

def test_two():
    assert is_prime(2) is True

def test_prime():
    assert is_prime(13) is True

def test_not_prime():
    assert is_prime(12) is False
