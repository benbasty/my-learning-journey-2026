"""Tests for P3 character category counter."""

from day06_exercises import count_character_types


CASES = [
    # input, expected dict
    ("Hi 2026!", {"letters": 2, "digits": 4, "whitespace": 1, "other": 1}),
    ("",         {"letters": 0, "digits": 0, "whitespace": 0, "other": 0}),
    (" \t\n",    {"letters": 0, "digits": 0, "whitespace": 3, "other": 0}),
    ("ABC",      {"letters": 3, "digits": 0, "whitespace": 0, "other": 0}),
    ("123",      {"letters": 0, "digits": 3, "whitespace": 0, "other": 0}),
    ("é健💪",    {"letters": 2, "digits": 0, "whitespace": 0, "other": 1}),
]


def test_expected_dictionaries():
    """Every case must return the exact expected dictionary."""
    for text, expected in CASES:
        result = count_character_types(text)
        assert result == expected, f"{text!r} -> {result} != {expected}"


def test_invariant_sum_equals_length():
    """The four counts must always sum to the string length."""
    for text, _expected in CASES:
        result = count_character_types(text)
        assert sum(result.values()) == len(text), (
            f"{text!r}: sum {sum(result.values())} != len {len(text)}"
        )


def test_invalid_input():
    """None must raise TypeError."""
    try:
        count_character_types(None)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError for None")


if __name__ == "__main__":
    tests = [
        test_expected_dictionaries,
        test_invariant_sum_equals_length,
        test_invalid_input,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS  {test.__name__}")
            passed += 1
        except AssertionError as error:
            print(f"FAIL  {test.__name__}: {error}")
    print(f"\n{passed}/{len(tests)} tests passed")