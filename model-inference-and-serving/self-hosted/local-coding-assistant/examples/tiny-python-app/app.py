"""Small sample application for the local coding assistant lab."""


def is_palindrome(value: str) -> bool:
    """Return True when value reads the same forwards and backwards.

    Whitespace and letter casing are ignored.
    """
    normalized = "".join(character.casefold() for character in value if character.isalnum())
    return normalized == normalized[::-1]


def most_frequent_word(sentence: str) -> str | None:
    """Return the most frequent word, ignoring case and punctuation.

    If multiple words share the highest frequency, return the first one
    encountered in the sentence. Return None when there are no words.
    """
    import re

    words = re.findall(r"\b[\w']+\b", sentence.casefold())
    if not words:
        return None

    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    highest_count = max(counts.values())
    return next(word for word in words if counts[word] == highest_count)
