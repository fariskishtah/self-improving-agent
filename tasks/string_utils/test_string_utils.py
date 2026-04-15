from string_utils import reverse_string, is_palindrome, count_vowels

def test_reverse_string():
    assert reverse_string("hello") == "olleh"

def test_is_palindrome_true():
    assert is_palindrome("madam") is True

def test_is_palindrome_false():
    assert is_palindrome("hello") is False

def test_count_vowels_basic():
    assert count_vowels("hello") == 2

def test_count_vowels_empty():
    assert count_vowels("") == 0
