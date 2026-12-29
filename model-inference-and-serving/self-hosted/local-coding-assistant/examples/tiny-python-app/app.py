def normalize_text(value: str) -> str:
    """Normalize text for simple comparisons."""
    return " ".join(value.strip().lower().split())


def is_palindrome(value: str) -> bool:
    """Return True when the normalized text reads the same both ways."""
    normalized = "".join(char for char in normalize_text(value) if char.isalnum())
    return normalized == normalized[::-1]
