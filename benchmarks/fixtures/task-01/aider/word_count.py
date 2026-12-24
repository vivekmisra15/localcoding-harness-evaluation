def count_words(text: str) -> int:
    """
    Count words separated by one or more whitespace characters.
    Return 0 for an empty string or a string containing only whitespace.
    Handle leading, trailing and repeated whitespace correctly.
    Do not count punctuation separately.
    """
    if not text.strip():
        return 0
    return len(text.split())
