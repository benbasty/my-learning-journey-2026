"""Tests for the Document Text Analyzer"""

from document_text_analyzer import (
    normalize_whitespace,
    normalize_text,
    tokenize_text,
    extract_vocabulary,
    count_frequency,
    calculate_relative_frequencies,
    find_most_frequent_words,
    validate_distribution,
    analyze_document,
)

# ============================================================
# 1. INTEGRATION TESTS  (10.1 test matrix) — FULL expected output
# ============================================================
# Each row: (id, input, expected words, expected vocabulary,
#            expected frequencies, expected probabilities,
#            expected most_frequent_words)
MATRIX = [
    (
        "T01", "Move, MOVE! Connect. Live fully.",
        ["move", "move", "connect", "live", "fully"],
        ["move", "connect", "live", "fully"],
        {"move": 2, "connect": 1, "live": 1, "fully": 1},
        {"move": 0.4, "connect": 0.2, "live": 0.2, "fully": 0.2},
        ["move"],
    ),
    (
        "T02", "",
        [], [], {}, {}, [],
    ),
    (
        "T03", " \t\n ",
        [], [], {}, {}, [],
    ),
    (
        "T04", "!!!...",
        [], [], {}, {}, [],
    ),
    (
        "T05", "dance dance dance",
        ["dance", "dance", "dance"],
        ["dance"],
        {"dance": 3},
        {"dance": 1.0},
        ["dance"],
    ),
    (
        "T06", "Dance DANCE dance",
        ["dance", "dance", "dance"],
        ["dance"],
        {"dance": 3},
        {"dance": 1.0},
        ["dance"],
    ),
    (
        "T07", "move,connect",
        ["move", "connect"],
        ["move", "connect"],
        {"move": 1, "connect": 1},
        {"move": 0.5, "connect": 0.5},
        ["move", "connect"],
    ),
    (
        "T08", "move dance move dance",
        ["move", "dance", "move", "dance"],
        ["move", "dance"],
        {"move": 2, "dance": 2},
        {"move": 0.5, "dance": 0.5},
        ["move", "dance"],
    ),
    (
        "T09", "AI-powered 2026",
        ["ai", "powered", "2026"],
        ["ai", "powered", "2026"],
        {"ai": 1, "powered": 1, "2026": 1},
        {"ai": 1 / 3, "powered": 1 / 3, "2026": 1 / 3},
        ["ai", "powered", "2026"],
    ),
    (
        "T10", "a b c",
        ["a", "b", "c"],
        ["a", "b", "c"],
        {"a": 1, "b": 1, "c": 1},
        {"a": 1 / 3, "b": 1 / 3, "c": 1 / 3},
        ["a", "b", "c"],
    ),
    (
        "T11", "move\tlive\nfully",
        ["move", "live", "fully"],
        ["move", "live", "fully"],
        {"move": 1, "live": 1, "fully": 1},
        {"move": 1 / 3, "live": 1 / 3, "fully": 1 / 3},
        ["move", "live", "fully"],
    ),
    (
        "T12", "健身，舞蹈",
        ["健身", "舞蹈"],
        ["健身", "舞蹈"],
        {"健身": 1, "舞蹈": 1},
        {"健身": 0.5, "舞蹈": 0.5},
        ["健身", "舞蹈"],
    ),
    (
        "T13", "Move💪Live",
        ["move", "live"],
        ["move", "live"],
        {"move": 1, "live": 1},
        {"move": 0.5, "live": 0.5},
        ["move", "live"],
    ),
]


def test_matrix():
    """Every matrix case must match the full expected output."""
    for case_id, raw, words, vocab, freq, probs, most in MATRIX:
        result = analyze_document(raw)
        assert result["words"] == words, case_id
        assert result["vocabulary"] == vocab, case_id
        assert result["word_frequencies"] == freq, case_id
        # probabilities compared with tolerance via validate + keys
        assert set(result["word_probabilities"]) == set(probs), case_id
        for key, expected in probs.items():
            assert abs(result["word_probabilities"][key] - expected) < 1e-9, (
                f"{case_id}: {key} {result['word_probabilities'][key]} != {expected}"
            )
        assert result["most_frequent_words"] == most, case_id
        # derived fields
        assert result["word_count"] == len(words), case_id
        assert result["vocabulary_size"] == len(vocab), case_id
        assert result["raw_text"] == raw, case_id
        assert result["character_count"] == len(raw), case_id
        assert result["normalized_text"] == " ".join(words), case_id


def test_t01_exact_output():
    """T01 must match the full expected dictionary exactly."""
    result = analyze_document("Move, MOVE! Connect. Live fully.")
    assert result == {
        "raw_text": "Move, MOVE! Connect. Live fully.",
        "normalized_text": "move move connect live fully",
        "character_count": 32,
        "word_count": 5,
        "vocabulary_size": 4,
        "words": ["move", "move", "connect", "live", "fully"],
        "vocabulary": ["move", "connect", "live", "fully"],
        "word_frequencies": {"move": 2, "connect": 1, "live": 1, "fully": 1},
        "word_probabilities": {
            "move": 0.4,
            "connect": 0.2,
            "live": 0.2,
            "fully": 0.2,
        },
        "most_frequent_words": ["move"],
    }


def test_invalid_inputs():
    """None, numbers, bool, list, dict must all raise TypeError."""
    bad_inputs = [None, 123, True, ["move", "dance"], {"text": "move"}]
    for bad in bad_inputs:
        try:
            analyze_document(bad)
        except TypeError:
            pass
        else:
            raise AssertionError(f"analyze_document({bad!r}) did not raise TypeError")


# ============================================================
# 2. EMPTY DOCUMENT  (10.2 mandatory edge case)
# ============================================================
def test_empty_document():
    assert analyze_document("") == {
        "raw_text": "",
        "normalized_text": "",
        "character_count": 0,
        "word_count": 0,
        "vocabulary_size": 0,
        "words": [],
        "vocabulary": [],
        "word_frequencies": {},
        "word_probabilities": {},
        "most_frequent_words": [],
    }


def test_whitespace_and_punctuation_only():
    for raw in [" \t\n ", "!!!...", "   ", "…——"]:
        result = analyze_document(raw)
        assert result["raw_text"] == raw
        assert result["character_count"] == len(raw)
        assert result["word_count"] == 0
        assert result["word_probabilities"] == {}
        assert result["most_frequent_words"] == []


# ============================================================
# 3. UNIT TESTS  (10.3 one function per component)
# ============================================================
def test_normalize_whitespace():
    assert normalize_whitespace("  a   b  ") == "a b"
    assert normalize_whitespace("") == ""
    assert normalize_whitespace("\t\n ") == ""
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


def test_normalize_text():
    assert normalize_text("Move, MOVE!") == "move move"
    assert normalize_text("") == ""
    assert normalize_text("!!!") == ""
    assert normalize_text("Café — déjà") == "café déjà"
    try:
        normalize_text(None)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError")


def test_tokenize_text():
    assert tokenize_text("move move connect") == ["move", "move", "connect"]
    assert tokenize_text("solo") == ["solo"]
    assert tokenize_text("") == []


def test_extract_vocabulary():
    assert extract_vocabulary(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]
    assert extract_vocabulary([]) == []


def test_count_frequency():
    assert count_frequency(["a", "a", "b"]) == {"a": 2, "b": 1}
    assert count_frequency([]) == {}


def test_calculate_relative_frequencies():
    assert calculate_relative_frequencies({"a": 4, "b": 4}) == {"a": 0.5, "b": 0.5}
    assert calculate_relative_frequencies({}) == {}
    # mixed zero and positive counts (required)
    assert calculate_relative_frequencies({"a": 0, "b": 2, "c": 2}) == {
        "a": 0.0,
        "b": 0.5,
        "c": 0.5,
    }
    # all-zero -> ValueError
    try:
        calculate_relative_frequencies({"a": 0, "b": 0})
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for all-zero counts")
    # negative -> ValueError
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


def test_find_most_frequent_words():
    assert find_most_frequent_words({"a": 3, "b": 1, "c": 3}) == ["a", "c"]
    assert find_most_frequent_words({"only": 5}) == ["only"]
    assert find_most_frequent_words({}) == []


def test_validate_distribution():
    assert validate_distribution({"a": 0.5, "b": 0.5}) is True
    assert validate_distribution({"a": 0, "b": 1}) is True
    assert validate_distribution({}) is False
    assert validate_distribution({"a": 0.5, "b": 0.6}) is False
    assert validate_distribution({"a": 0.4, "b": 0.4}) is False
    assert validate_distribution({"a": 1.5, "b": -0.5}) is False
    assert validate_distribution({"a": -0.1, "b": 1.1}) is False
    assert validate_distribution({"a": True}) is False
    assert validate_distribution({"a": "1.0"}) is False
    assert validate_distribution({"a": float("nan")}) is False
    assert validate_distribution({"a": float("inf")}) is False
    assert validate_distribution({"a": float("-inf")}) is False
    assert validate_distribution({"a": 10**1000}) is False
    assert validate_distribution(None) is False
    assert validate_distribution([0.5, 0.5]) is False
    assert validate_distribution({"a": -0.1, "b": 0.6, "c": 0.5}) is False
    assert validate_distribution({"a": 1.1}) is False


def test_validate_distribution_never_raises():
    """The huge-int edge case must return False, not raise."""
    bad_inputs = [
        None, [0.5, 0.5], "text",
        {"a": True}, {"a": "1.0"}, {"a": None},
        {"a": float("nan")}, {"a": float("inf")}, {"a": float("-inf")},
        {"a": 10**1000}, {"a": -10**1000},
        {"a": 1.5}, {"a": -0.5}, {"a": 0.4, "b": 0.4},
        {},
    ]
    for bad in bad_inputs:
        try:
            result = validate_distribution(bad)
        except Exception as exc:  # noqa: BLE001
            raise AssertionError(
                f"validate_distribution({bad!r}) raised {type(exc).__name__}: {exc}"
            )
        assert result is False, f"validate_distribution({bad!r}) != False"


# ============================================================
# 4. INVARIANTS  (10.4 must hold for every report)
# ============================================================
def test_invariants():
    for case_id, raw, _words, _vocab, _freq, _probs, _most in MATRIX:
        result = analyze_document(raw)
        assert result["word_count"] == len(result["words"]), case_id
        assert result["vocabulary_size"] == len(result["vocabulary"]), case_id
        assert result["word_count"] == sum(result["word_frequencies"].values()), case_id
        assert result["vocabulary_size"] == len(result["word_frequencies"]), case_id
        assert set(result["vocabulary"]) == set(result["word_frequencies"]), case_id
        if result["word_count"] > 0:
            assert set(result["word_frequencies"]) == set(result["word_probabilities"]), case_id
            assert validate_distribution(result["word_probabilities"]), case_id
        else:
            assert result["word_probabilities"] == {}, case_id


# ============================================================
# 5. REGRESSION  (10.5 bug must never come back)
# ============================================================
def test_regression_move_connect():
    assert normalize_text("move,connect") == "move connect"


# ============================================================
# RUNNER
# ============================================================
if __name__ == "__main__":
    tests = [
        test_matrix,
        test_t01_exact_output,
        test_invalid_inputs,
        test_empty_document,
        test_whitespace_and_punctuation_only,
        test_normalize_whitespace,
        test_normalize_text,
        test_tokenize_text,
        test_extract_vocabulary,
        test_count_frequency,
        test_calculate_relative_frequencies,
        test_calculate_relative_frequencies_does_not_mutate_input,
        test_find_most_frequent_words,
        test_validate_distribution,
        test_validate_distribution_never_raises,
        test_invariants,
        test_regression_move_connect,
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
    if passed != len(tests):
        raise SystemExit(1)