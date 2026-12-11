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
# 1. INTEGRATION TESTS  (10.1 test matrix)
# ============================================================
# Each row: (id, input, expected word count, expected unique count,
#            expected most frequent words)

MATRIX = [
    ("T01", "Move, MOVE! Connect. Live fully.", 5, 4, ["move"]),
    ("T02", "", 0, 0, []),
    ("T03", " \t\n ", 0, 0, []),
    ("T04", "!!!...", 0, 0, []),
    ("T05", "dance dance dance", 3, 1, ["dance"]),
    ("T06", "Dance DANCE dance", 3, 1, ["dance"]),
    ("T07", "move,connect", 2, 2, ["move", "connect"]),
    ("T08", "move dance move dance", 4, 2, ["move", "dance"]),
    ("T09", "AI-powered 2026", 3, 3, ["ai", "powered", "2026"]),
    ("T10", "a b c", 3, 3, ["a", "b", "c"]),
    ("T11", "move\tlive\nfully", 3, 3, ["move", "live", "fully"]),
    ("T12", "健身，舞蹈", 2, 2, ["健身", "舞蹈"]),
    ("T13", "Move💪Live", 2, 2, ["move", "live"]),
]


def test_matrix():
    """Check every row of the test matrix."""
    for case_id, raw, words, unique, most in MATRIX:
        result = analyze_document(raw)
        assert result["word_count"] == words, case_id
        assert result["vocabulary_size"] == unique, case_id
        assert result["most_frequent_words"] == most, case_id
        assert result["raw_text"] == raw, case_id
        assert result["character_count"] == len(raw), case_id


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
    """analyze_document('') must return this exact dictionary."""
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
    """Whitespace-only or punctuation-only text: keep raw text, no words."""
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


def test_normalize_text():
    assert normalize_text("Move, MOVE!") == "move move"
    assert normalize_text("") == ""
    assert normalize_text("!!!") == ""
    assert normalize_text("Café — déjà") == "café déjà"   # Unicode letters kept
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
    # normal case
    assert calculate_relative_frequencies({"a": 4, "b": 4}) == {"a": 0.5, "b": 0.5}
    # empty dict -> empty dict
    assert calculate_relative_frequencies({}) == {}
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


def test_find_most_frequent_words():
    assert find_most_frequent_words({"a": 3, "b": 1, "c": 3}) == ["a", "c"]
    assert find_most_frequent_words({"only": 5}) == ["only"]
    assert find_most_frequent_words({}) == []


def test_validate_distribution():
    assert validate_distribution({"a": 0.5, "b": 0.5}) is True
    assert validate_distribution({}) is False                # empty
    assert validate_distribution({"a": 0.5, "b": 0.6}) is False   # sum != 1
    assert validate_distribution({"a": 1.5, "b": -0.5}) is False  # out of range
    assert validate_distribution({"a": True}) is False       # bool
    assert validate_distribution({"a": "x"}) is False        # not a number
    assert validate_distribution({"a": float("nan")}) is False    # NaN
    assert validate_distribution({"a": float("inf")}) is False    # infinity


# ============================================================
# 4. INVARIANTS  (10.4 must hold for every report)
# ============================================================
def test_invariants():
    """These relationships must be true for every input in the matrix."""
    for case_id, raw, _words, _unique, _most in MATRIX:
        result = analyze_document(raw)

        # counts match lengths
        assert result["word_count"] == len(result["words"]), case_id
        assert result["vocabulary_size"] == len(result["vocabulary"]), case_id

        # counts match frequency dictionary
        assert result["word_count"] == sum(result["word_frequencies"].values()), case_id
        assert result["vocabulary_size"] == len(result["word_frequencies"]), case_id

        # same words in vocabulary, frequencies and probabilities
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
    """Bug: 'move,connect' became 'moveconnect'. It must stay 'move connect'."""
    assert normalize_text("move,connect") == "move connect"


# ============================================================
# RUNNER — calls every test function above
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
        test_find_most_frequent_words,
        test_validate_distribution,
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