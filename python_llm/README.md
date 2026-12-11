# Document Text Analyzer V1.0

A small program that normalizes raw text, tokenizes it,
counts word frequencies, and produces a structured analysis report.

## Purpose

Turn raw text into a deterministic analysis dictionary suitable for inspection,
testing, and downstream use. The operations consist of: per-character normalization,
whitespace splitting, dictionary-based counting, and a probability distribution check.

## Input contract

`analyze_document(raw_text)` accepts a single argument:

- **Required type:** `str`
- **Any string is valid**, including empty strings, whitespace-only strings,
  punctuation-only strings, Unicode text (letters and digits in any script),
  and strings containing symbols/emoji.
- **Invalid types raise `TypeError`:** `None`, numbers, booleans, lists, dicts,
  etc.

Normalization policy (applied before tokenization):

1. Lowercase the text (`str.lower`).
2. Replace every character that is **not** alphanumeric (`str.isalnum()`) and
   **not** whitespace (`str.isspace()`) with a single space. This is
   Unicode-aware: `"é".isalnum()` and `"健".isalnum()` are `True`, so letters
   and digits in any script survive; symbols such as `,`, `!`, `—`, `…`, and
   emoji are replaced.
3. Collapse all whitespace runs to single spaces and strip leading/trailing
   whitespace.

## Output fields

`analyze_document` returns a `dict` with exactly these keys, in this order:

| Field | Type | Meaning |
|---|---|---|
| `raw_text` | `str` | The original input, unmodified. |
| `normalized_text` | `str` | Result of the normalization policy. |
| `character_count` | `int` | `len(raw_text)`. |
| `word_count` | `int` | Number of tokens in `words`. |
| `vocabulary_size` | `int` | Number of unique words. |
| `words` | `list[str]` | Tokens in order of appearance. |
| `vocabulary` | `list[str]` | Unique words in first-appearance order. |
| `word_frequencies` | `dict[str,int]` | Occurrence count per word. |
| `word_probabilities` | `dict[str,float]` | Relative frequency per word (`{}` for empty documents). |
| `most_frequent_words` | `list[str]` | Every word tied at the maximum frequency (`[]` for empty). |

The empty document is a valid analysis and returns all-zero counts and empty
collections. `word_probabilities` is `{}` in that case and is **not** validated
as a distribution (an empty dict is not a probability distribution).

## Running tests

The test suite is plain Python and lives in `test_document_text_analyzer.py`.
From the same directory as `document_text_analyzer.py`:

```bash
python test_document_text_analyzer.py