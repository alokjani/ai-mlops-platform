from app import is_palindrome, most_frequent_word


def test_is_palindrome_ignores_case_and_spaces():
    assert is_palindrome("Never odd or even")


def test_is_palindrome_rejects_non_palindrome():
    assert not is_palindrome("platform")


def test_most_frequent_word_ignores_case_and_punctuation():
    assert most_frequent_word("Code, code. Python!") == "code"


def test_most_frequent_word_empty_input():
    assert most_frequent_word("   !!! ") is None


def test_most_frequent_word_tie_returns_first_word():
    assert most_frequent_word("red blue red blue") == "red"
