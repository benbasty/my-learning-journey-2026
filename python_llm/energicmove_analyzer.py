"""EnergicMove Intelligent Data Analyzer V1.0"""

import math


REQUIRED_FIELDS = ["id", "new", "attended", "rating", "feedback"]
TARGET_VECTOR = [0.85, 0.90, 0.80]
POSITIVE_RATING_THRESHOLD = 4
RATING_MIN = 1
RATING_MAX = 5

# B1. Validation

def validate_dataset(records):
    if not isinstance(records, list):
        raise TypeError(f"Dataset must be a list, instead we got {type(records).__name__}")


def validate_record_structure(record, index):
    if not isinstance(record, dict):
        raise TypeError(f"Record at index {index} must be a dictionary, instead we got {type(record).__name__}")

    missing = []
    for field in REQUIRED_FIELDS:
        if field not in record:
            missing.append(field)
    if missing:
        raise ValueError(
            f"Record at index {index} is missing required field(s): "
            f"{sorted(missing)}."
        )

    unexpected = []
    for field in record:
        if field not in REQUIRED_FIELDS:
            unexpected.append(field)
    if unexpected:
        raise ValueError(
            f"Record at index {index} has unexpected field(s): "
            f"{sorted(unexpected)}."
        )


def validate_id(record, index):
    booking_id = record["id"]
    if not isinstance(booking_id, str):
        raise TypeError(f"Record at index {index}: 'id' must be a string")
    if booking_id == "":
        raise ValueError(f"Record at index {index}: 'id' must be non-empty.")
    if booking_id != booking_id.strip():
        raise ValueError(
            f"Record at index {index}: 'id' must not contain surrounding"
            f"whitespace, got {booking_id!r}."
        )
    return booking_id


def validate_bool_field(record, field, index):
    value = record[field]
    if type(value) is not bool:
        raise TypeError(f"Record at index {index}: '{field}' must be a bool")
    return value


def validate_feedback(record, index):
    feedback = record["feedback"]
    if not isinstance(feedback, str):
        raise TypeError(f"Record at index {index}: 'feedback' must be a string")
    return feedback


def validate_rating_value(rating, index):
    if type(rating) is bool or not isinstance(rating, int):
        raise TypeError(
            f"Record at index {index}: 'rating' must be an int or None")
    if rating < RATING_MIN or rating > RATING_MAX:
        raise ValueError(
            f"Record at index {index}: 'rating' must be between "
            f"{RATING_MIN} and {RATING_MAX}, got {rating}."
        )


def validate_rating(record, index):
    rating = record["rating"]
    if rating is None:
        return
    validate_rating_value(rating, index)


def validate_business_consistency(record, index, attended):
    rating = record["rating"]
    feedback = record["feedback"]

    if attended:
        if rating is None:
            raise ValueError(
                f"Record at index {index}: an attendee must have a valid "
                f"rating (rating=None is inconsistent with attended=True)."
            )
    else:
        if rating is not None:
            raise ValueError(
                f"Record at index {index}: a non-attendee must have "
                f"rating=None, got {rating!r}."
            )
        if feedback.strip() != "":
            raise ValueError(
                f"Record at index {index}: a non-attendee cannot provide "
                f"feedback, got {feedback!r}."
            )


def validate_records(records):
    validate_dataset(records)

    validated = []
    seen_ids = []

    for index, record in enumerate(records):
        validate_record_structure(record, index)

        booking_id = validate_id(record, index)
        if booking_id in seen_ids:
            raise ValueError(
                f"Record at index {index}: duplicate booking id "
                f"{booking_id!r}."
            )
        seen_ids.append(booking_id)

        new_flag = validate_bool_field(record, "new", index)
        attended = validate_bool_field(record, "attended", index)
        validate_rating(record, index)
        validate_feedback(record, index)
        validate_business_consistency(record, index, attended)

        validated.append(
            {
                "id": booking_id,
                "new": new_flag,
                "attended": attended,
                "rating": record["rating"],
                "feedback": record["feedback"],
            }
        )

    return validated


# B2. Attendance analysis

def _safe_rate(numerator, denominator):
    if denominator == 0:
        return None
    return numerator / denominator


def analyze_attendance(records):
    registrations = len(records)
    attended = 0
    for record in records:
        if record["attended"]:
            attended += 1
    absent = registrations - attended

    new_records = []
    returning_records = []
    for record in records:
        if record["new"]:
            new_records.append(record)
        else:
            returning_records.append(record)

    new_attended = 0
    for record in new_records:
        if record["attended"]:
            new_attended += 1

    returning_attended = 0
    for record in returning_records:
        if record["attended"]:
            returning_attended += 1

    return {
        "registrations": registrations,
        "attended": attended,
        "absent": absent,
        "attendance_rate": _safe_rate(attended, registrations),
        "absence_rate": _safe_rate(absent, registrations),
        "new_attendance_rate": _safe_rate(new_attended, len(new_records)),
        "returning_attendance_rate": _safe_rate(
            returning_attended, len(returning_records)
        ),
    }

# B3. Customer satisfaction analysis

def _population_variance(values, mean):
    total = 0
    for value in values:
        total += (value - mean) ** 2
    return total / len(values)


def _median(sorted_values):
    n = len(sorted_values)
    mid = n // 2
    if n % 2 == 1:
        return sorted_values[mid]
    return (sorted_values[mid - 1] + sorted_values[mid]) / 2


def analyze_ratings(records):
    ratings = []
    for record in records:
        if record["attended"] and record["rating"] is not None:
            ratings.append(record["rating"])

    count = len(ratings)
    if count == 0:
        return {
            "count": 0,
            "mean": None,
            "median": None,
            "minimum": None,
            "maximum": None,
            "range": None,
            "variance": None,
            "standard_deviation": None,
            "positive_rate": None,
        }

    float_ratings = []
    for value in ratings:
        float_ratings.append(float(value))

    total = 0
    for value in float_ratings:
        total += value
    mean = total / count

    sorted_ratings = sorted(float_ratings)
    minimum = sorted_ratings[0]
    maximum = sorted_ratings[-1]
    variance = _population_variance(float_ratings, mean)

    positive_count = 0
    for value in float_ratings:
        if value >= POSITIVE_RATING_THRESHOLD:
            positive_count += 1

    return {
        "count": count,
        "mean": mean,
        "median": _median(sorted_ratings),
        "minimum": minimum,
        "maximum": maximum,
        "range": maximum - minimum,
        "variance": variance,
        "standard_deviation": math.sqrt(variance),
        "positive_rate": positive_count / count,
    }


# ---------------------------------------------------------------------------
# B4. Customer feedback analysis
# ---------------------------------------------------------------------------

def tokenize_feedback(text):
    lowered = text.lower()
    tokens = []
    current = []

    for ch in lowered:
        if ch.isalpha():
            current.append(ch)
        else:
            if current:
                tokens.append("".join(current))
                current = []

    if current:
        tokens.append("".join(current))

    return tokens


def analyze_feedback(records):
    tokens = []
    for record in records:
        if record["attended"]:
            tokens.extend(tokenize_feedback(record["feedback"]))

    total_words = len(tokens)
    if total_words == 0:
        return {
            "total_words": 0,
            "vocabulary_size": 0,
            "frequencies": {},
            "probabilities": {},
            "most_frequent_words": [],
        }

    frequencies = {}
    for token in tokens:
        if token in frequencies:
            frequencies[token] += 1
        else:
            frequencies[token] = 1

    probabilities = {}
    for word in frequencies:
        probabilities[word] = frequencies[word] / total_words

    max_freq = max(frequencies.values())
    most_frequent_words = []
    for word in frequencies:
        if frequencies[word] == max_freq:
            most_frequent_words.append(word)
    most_frequent_words = sorted(most_frequent_words)

    return {
        "total_words": total_words,
        "vocabulary_size": len(frequencies),
        "frequencies": frequencies,
        "probabilities": probabilities,
        "most_frequent_words": most_frequent_words,
    }


# B5. Business performance vector

def _magnitude(vector):
    total = 0
    for value in vector:
        total += value * value
    return math.sqrt(total)


def _dot(a, b):
    total = 0
    for i in range(len(a)):
        total += a[i] * b[i]
    return total


def analyze_performance(attendance, ratings):
    target_vector = []
    for value in TARGET_VECTOR:
        target_vector.append(value)
    target_magnitude = _magnitude(target_vector)

    attendance_rate = attendance["attendance_rate"]
    mean_rating = ratings["mean"]
    positive_rate = ratings["positive_rate"]

    components_available = (
        attendance_rate is not None
        and mean_rating is not None
        and positive_rate is not None
    )

    if not components_available:
        return {
            "observed_vector": None,
            "target_vector": target_vector,
            "observed_magnitude": None,
            "target_magnitude": target_magnitude,
            "dot_product": None,
            "cosine_similarity": None,
            "all_targets_met": None,
        }

    observed_vector = [
        attendance_rate,
        mean_rating / 5.0,
        positive_rate,
    ]
    observed_magnitude = _magnitude(observed_vector)
    dot_product = _dot(observed_vector, target_vector)

    if observed_magnitude == 0.0 or target_magnitude == 0.0:
        cosine_similarity = None
    else:
        cosine_similarity = dot_product / (
            observed_magnitude * target_magnitude
        )

    all_targets_met = True
    for i in range(len(observed_vector)):
        if observed_vector[i] < target_vector[i]:
            all_targets_met = False

    return {
        "observed_vector": observed_vector,
        "target_vector": target_vector,
        "observed_magnitude": observed_magnitude,
        "target_magnitude": target_magnitude,
        "dot_product": dot_product,
        "cosine_similarity": cosine_similarity,
        "all_targets_met": all_targets_met,
    }

# Orchestration

def analyze_bookings(records):
    validated = validate_records(records)

    attendance = analyze_attendance(validated)
    ratings = analyze_ratings(validated)
    feedback = analyze_feedback(validated)
    performance = analyze_performance(attendance, ratings)

    return {
        "attendance": attendance,
        "ratings": ratings,
        "feedback": feedback,
        "performance": performance,
    }