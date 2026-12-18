# Exercise P1: String inspection
def inspect_text(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    length = len(text)
    is_empty = length == 0
    return {
        "length": length,
        "first_character": text[0] if not is_empty else None,
        "last_character": text[-1] if not is_empty else None,
        "uppercase": text.upper(),
        "lowercase": text.lower(),
        "is_empty": is_empty
    }
#test
print(inspect_text("Dance"))
print(inspect_text(""))
print(inspect_text("A"))
print(inspect_text("   "))

# Exercise P2: Whitespace normalization
def normalize_whitespace(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    stripped = text.strip()
    words = stripped.split()
    normalized = " ".join(words)
    return normalized
#test
print(normalize_whitespace("  Move \n Connect\tLive  "))

# Exercise P3: Character classification
def count_character_types(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    counts = {
        "letters": 0,
        "digits": 0,
        "whitespace": 0,
        "other": 0,
    }

    for char in text:
        if char.isalpha():
            counts["letters"] += 1
        elif char.isdigit():
            counts["digits"] += 1
        elif char.isspace():
            counts["whitespace"] += 1
        else:
            counts["other"] += 1

    return counts

# Exercise P4: Relative frequency conversion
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

print(calculate_relative_frequencies({
    "dance": 4,
    "move": 3,
    "live": 1}))

# Exercise P5: Probability validation and reuse
import math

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
assert validate_distribution({"a": -0.1, "b": 0.6, "c": 0.5}) is False
assert validate_distribution({"a": 1.1}) is False

def relative_frequency(part, total):
    if not isinstance(part, int) or isinstance(part, bool):
        raise TypeError("Part must be an integer")
    if not isinstance(total, int) or isinstance(total, bool):
        raise TypeError("Total must be an integer")
    if total <= 0:
        raise ValueError("Whole must be positive")
    if part < 0 or part > total:
        raise ValueError("Part must be between 0 and whole")
    return part / total

def conditional_probability(joint_count, condition_count):
    return relative_frequency(joint_count, condition_count)