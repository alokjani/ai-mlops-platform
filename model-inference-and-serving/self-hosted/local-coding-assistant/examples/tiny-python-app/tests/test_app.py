from app import is_palindrome, normalize_text


def test_normalize_text_collapses_whitespace_and_case():
    assert normalize_text("  Hello   WORLD ") == "hello world"


def test_is_palindrome_ignores_case_and_punctuation():
    assert is_palindrome("A man, a plan, a canal: Panama")


def test_non_palindrome_returns_false():
    assert not is_palindrome("local model")
