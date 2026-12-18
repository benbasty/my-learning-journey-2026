"""Independent tests for day06_exercises.py (P1–P5).

All expected values are hard-coded literals. No production function is used
to compute an expected value.
"""

import math

from day06_exercises import (
    inspect_text,
    normalize_whitespace,
    count_character_types,
    calculate_relative_frequencies,
    validate_distribution,
    relative_frequency,
    conditional_probability,
)


# ------------------------------------------------------------------
# P1: inspect_text
# ------------------------------------------------------------------
def test_inspect_text():
    result = inspect_text("Dance")
    assert result == {
        "length": 5,
        "first_character": "D",
        "last_character": "e",
        "uppercase": "DANCE",
        "lowercase": "dance",
        "is_empty": False,
    }
    # empty string
    empty = inspect_text("")
    assert empty == {
        "length": 0,
        "first_character": None,
        "last_character": None,
        "uppercase": "",
        "lowercase": "",
        "is_empty": True,
    }
    # single character
    single = inspect_text("A")
    assert single["length"] == 1
    assert single["first_character"] == "A"
    assert single["last_character"] == "A"
    assert single["is_empty"] is False
    # whitespace is not empty
    spaces = inspect_text("   ")
    assert spaces["length"] == 3
    assert spaces["is_empty"] is False
    # invalid type
    try:
        inspect_text(None)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for None")


# ------------------------------------------------------------------
# P2: normalize_whitespace
# ------------------------------------------------------------------
def test_normalize_whitespace():
    assert normalize_whitespace("  Move \n Connect\tLive  ") == "Move Connect Live"
    assert normalize_whitespace("") == ""
    assert normalize_whitespace(" \t\n ") == ""
    # invalid type branch (required)
    try:
        normalize_whitespace(None)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for None")
    try:
        normalize_whitespace(123)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for int")


# ------------------------------------------------------------------
# P3: count_character_types
# ------------------------------------------------------------------
def test_count_character_types():
    cases = [
        ("Hi 2026!", {"letters": 2, "digits": 4, "whitespace": 1, "other": 1}),
        ("",         {"letters": 0, "digits": 0, "whitespace": 0, "other": 0}),
        (" \t\n",    {"letters": 0, "digits": 0, "whitespace": 3, "other": 0}),
        ("ABC",      {"letters": 3, "digits": 0, "whitespace": 0, "other": 0}),
        ("123",      {"letters": 0, "digits": 3, "whitespace": 0, "other": 0}),
        ("é健💪",    {"letters": 2, "digits": 0, "whitespace": 0, "other": 1}),
    ]
    for text, expected in cases:
        result = count_character_types(text)
        assert result == expected, f"{text!r} -> {result} != {expected}"
        # invariant: buckets sum to the string length
        assert sum(result.values()) == len(text), f"{text!r}"
    # invalid type
    try:
        count_character_types(None)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for None")


# ------------------------------------------------------------------
# P4: calculate_relative_frequencies
# ------------------------------------------------------------------
def test_calculate_relative_frequencies():
    # normal case
    assert calculate_relative_frequencies({"dance": 4, "move": 3, "live": 1}) == {
        "dance": 0.5,
        "move": 0.375,
        "live": 0.125,
    }
    # empty dict
    assert calculate_relative_frequencies({}) == {}
    # mixed zero and positive counts (required)
    assert calculate_relative_frequencies({"a": 0, "b": 2, "c": 2}) == {
        "a": 0.0,
        "b": 0.5,
        "c": 0.5,
    }
    # all-zero counts -> ValueError
    try:
        calculate_relative_frequencies({"a": 0, "b": 0})
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for all-zero counts")
    # negative count -> ValueError
    try:
        calculate_relative_frequencies({"a": -1})
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for negative count")
    # float count -> TypeError (required)
    try:
        calculate_relative_frequencies({"a": 1.5})
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for float count")
    # string count -> TypeError (required)
    try:
        calculate_relative_frequencies({"a": "2"})
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for string count")
    # bool count -> TypeError
    try:
        calculate_relative_frequencies({"a": True})
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for bool count")
    # non-dict -> TypeError
    try:
        calculate_relative_frequencies("nope")
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for non-dict")


def test_calculate_relative_frequencies_does_not_mutate_input():
    original = {"a": 2, "b": 2}
    snapshot = {"a": 2, "b": 2}
    calculate_relative_frequencies(original)
    assert original == snapshot, "input dictionary was mutated"


# ------------------------------------------------------------------
# P5: validate_distribution + relative_frequency + conditional_probability
# ------------------------------------------------------------------
def test_validate_distribution():
    assert validate_distribution({"a": 0.5, "b": 0.5}) is True
    assert validate_distribution({"a": 0, "b": 1}) is True
    assert validate_distribution({}) is False
    assert validate_distribution({"a": 0.5, "b": 0.6}) is False      # sum 1.1
    assert validate_distribution({"a": 0.4, "b": 0.4}) is False      # sum 0.8
    assert validate_distribution({"a": 1.5, "b": -0.5}) is False     # out of range
    assert validate_distribution({"a": -0.1, "b": 1.1}) is False     # out of range
    assert validate_distribution({"a": True}) is False               # bool
    assert validate_distribution({"a": "1.0"}) is False              # string
    assert validate_distribution({"a": float("nan")}) is False       # NaN
    assert validate_distribution({"a": float("inf")}) is False       # +inf
    assert validate_distribution({"a": float("-inf")}) is False      # -inf
    assert validate_distribution({"a": 10**1000}) is False           # huge int, no overflow
    assert validate_distribution(None) is False
    assert validate_distribution([0.5, 0.5]) is False
    # the huge-int case must return False, not raise
    try:
        validate_distribution({"a": 10**1000})
    except Exception as exc:  # noqa: BLE001
        raise AssertionError(f"raised {type(exc).__name__}: {exc}")


def test_relative_frequency():
    assert relative_frequency(1, 4) == 0.25
    assert relative_frequency(0, 4) == 0.0
    assert relative_frequency(4, 4) == 1.0
    try:
        relative_frequency(-1, 4)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for negative part")
    try:
        relative_frequency(5, 4)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for part > total")
    try:
        relative_frequency(1, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for total <= 0")
    try:
        relative_frequency(True, 4)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for bool part")


def test_conditional_probability_reuses_relative_frequency():
    assert conditional_probability(1, 4) == 0.25
    assert conditional_probability(2, 8) == 0.25
    try:
        conditional_probability(-1, 4)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError (delegated)")


# ------------------------------------------------------------------
# Runner
# ------------------------------------------------------------------
if __name__ == "__main__":
    tests = [
        test_inspect_text,
        test_normalize_whitespace,
        test_count_character_types,
        test_calculate_relative_frequencies,
        test_calculate_relative_frequencies_does_not_mutate_input,
        test_validate_distribution,
        test_relative_frequency,
        test_conditional_probability_reuses_relative_frequency,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS  {test.__name__}")
            passed += 1
        except AssertionError as error:
            print(f"FAIL  {test.__name__}: {error}")
        except Exception as error:
            print(f"ERROR {test.__name__}: {type(error).__name__}: {error}")
    print(f"\n{passed}/{len(tests)} tests passed")