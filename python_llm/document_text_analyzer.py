"""Document Text Analyzer V1.0."""

import math


def normalize_whitespace(text):
    """Normalize whitespace while preserving other characters."""
    if not isinstance(text, str):
            raise TypeError("Input must be a string")
    normalized_white_space_text = " ".join(text.split())
    return normalized_white_space_text


def normalize_text(text):
    """Normalize raw text according to the V1.0 policy."""
    # Validate the input
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    # convert it to lowercase
    text = text.lower()
    # replace non-alphanumeric characters with spaces
    chars = []
    for char in text:
        if char.isalnum() or char.isspace():
            chars.append(char)
        else:
            chars.append(" ")
    text = "".join(chars)
    # normalize whitespace
    text = normalize_whitespace(text)
    return text


def tokenize_text(normalized_text):
    """Split normalized text into words."""
    return normalized_text.split()


def extract_vocabulary(words):
    """Extract unique words in first-appearance order."""
    vocabulary = []
    for word in words:
        if word not in vocabulary:
            vocabulary.append(word)
    return vocabulary


def count_frequency(words):
    """Count word occurrences."""
    frequencies = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies


def calculate_relative_frequencies(frequencies):
    if not isinstance(frequencies, dict):
        raise TypeError("Input must be a dictionary")

    total = 0
    result = {}

    for key, count in frequencies.items():
        if isinstance(count, bool) or not isinstance(count, int):
            raise TypeError(f"Count for {key!r} must be an integer")
        if count < 0:
            raise ValueError(f"Count for {key!r} must be nonnegative")
        total += count
        result[key] = count

    if not frequencies:
        return {}

    if total == 0:
        raise ValueError("Cannot compute relative frequencies when all counts are zero")

    for key in result:
        result[key] /= total
    return result


def find_most_frequent_words(frequencies):
    """Return all words tied for maximum frequency."""
    if not frequencies:
        return []
    highest_frequency_value = max(frequencies.values())
    modes = []
    for value in frequencies:
        if frequencies[value] == highest_frequency_value:
            modes.append(value)
    return modes


def validate_distribution(probabilities):
    """Check whether a dictionary is a valid distribution."""
    if not isinstance(probabilities, dict) or not probabilities:
        return False
    total = 0.0
    for value in probabilities.values():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return False
        if value < 0 or value > 1:
            return False
        if not math.isfinite(value):
            return False
        total += value
    return math.isclose(total, 1.0)


def analyze_document(raw_text):
    """Return a structured analysis of a raw document."""
    if not isinstance(raw_text, str):
        raise TypeError("Input must be a string")

    normalized_text = normalize_text(raw_text)
    words = tokenize_text(normalized_text)
    vocabulary = extract_vocabulary(words)
    frequencies = count_frequency(words)

    if not words:
        return {
            "raw_text": raw_text,
            "normalized_text": normalized_text,
            "character_count": len(raw_text),
            "word_count": 0,
            "vocabulary_size": 0,
            "words": [],
            "vocabulary": [],
            "word_frequencies": {},
            "word_probabilities": {},
            "most_frequent_words": [],
        }

    probabilities = calculate_relative_frequencies(frequencies)

    if not validate_distribution(probabilities):
        raise ValueError("Internal error: probabilities do not form a valid distribution")

    return {
        "raw_text": raw_text,
        "normalized_text": normalized_text,
        "character_count": len(raw_text),
        "word_count": len(words),
        "vocabulary_size": len(vocabulary),
        "words": words,
        "vocabulary": vocabulary,
        "word_frequencies": frequencies,
        "word_probabilities": probabilities,
        "most_frequent_words": find_most_frequent_words(frequencies),
    }

# print(normalize_text("HELLO World!"))
# print(normalize_text("move,connect"))
# print(normalize_text("AI-powered"))
# print(normalize_text("Don't stop!"))
# print(normalize_text("3.14"))
# print(normalize_text("Move\t\nLive"))
# print(normalize_text("健身，舞蹈"))
# print(validate_distribution({"a": 0.5, "b": 0.5}))
# print(validate_distribution({"a": 0, "b": 1}))
# print(validate_distribution({"a": -0.1, "b": 1.1}))
# print(validate_distribution({"a": -0.1, "b": 0.6, "c": 0.5}))
# print(validate_distribution({"a": 1.1}))
# print(validate_distribution({"a": 0.4, "b": 0.4}))
# print(validate_distribution({"a": True}))
# print(validate_distribution({"a": "1.0"}))
# print(validate_distribution({"a": float("nan")}))
# print(validate_distribution({"a": float("inf")}))
# print(validate_distribution({"a": 10**1000}))
# print(validate_distribution({}))
# print(validate_distribution(None))
# print(validate_distribution([0.5, 0.5]))