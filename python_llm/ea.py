REQUIRED_FIELDS = ["id", "new", "attended", "rating", "feedback"]
RATING_MIN = 1
RATING_MAX = 5

def validate_dataset_container(records):
    if not isinstance(records, list):
        raise TypeError(f"Dataset must be a list. Got {type(records).__name__}")

def validate_record_structure(record, index):
    if not isinstance(record, dict):
        raise TypeError(f"Record at index {index} must be a dictionary. Got {type(record).__name__}")

    missing = []
    for field in REQUIRED_FIELDS:
        if field not in record:
            missing.append(field)
    if missing:
        raise ValueError(f"Record at index {index} is missing required field(s): "
                         f"{sorted(missing)}."
        )
    unexpected = []
    for field in record:
        if field not in REQUIRED_FIELDS:
            unexpected.append(field)
    if unexpected:
        raise ValueError(f"Record at index {index} has unexpected field(s): "
                         f"{sorted(unexpected)}."
        )

def validate_id(record, index):
    booking_id = record["id"]
    if not isinstance(booking_id, str):
        raise TypeError(f"Record at {index}: 'id' must be a string, got {type(booking_id).__name__}.")
    if booking_id == "":
        raise ValueError(f"Record at {index}: 'id' must not be empty.")
    if booking_id != booking_id.strip():
        raise ValueError(f"Record at {index}: 'id' must not contain surrounding whitespace, got {booking_id!r}.")
    return booking_id

def validate_bool_field(record, field, index):
    value = record[field]
    if type(value) is not bool: #only accepts actual bool objects, nothing else
        raise TypeError(f"Record at {index}: 'field' must be a bool, got {type(value).__name__}")
    return value

def validate_feedback(record, index):
    feedback = record["feedback"]
    if not isinstance(feedback, str):
        raise TypeError(f"Record at {index}: 'feedback' must be a string, got {type(feedback).__name__}.")
    return feedback

def validate_rating_value(rating, index):
    if type(rating) is bool or not isinstance(rating, int):
        raise TypeError(f"Record at index {index}: 'rating' must be an int or None, got {type(rating).__name__}.")

    if rating < RATING_MIN or rating > RATING_MAX:
        raise ValueError(f"Record at {index} 'index' must be between {RATING_MIN} and {RATING_MAX}, got {rating}.")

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
            raise ValueError(f"Record at {index} 'index' must have a valid rating")
    else:
        if rating is not None:
            raise ValueError(f"Record at index {index}: a non-attendee must have rating=None, got {rating!r}.")
        if feedback.strip() != "":
            raise ValueError(f"Record at index {index}: a non-attendee cannot provide feedback, got {feedback!r}.")

# step 32

