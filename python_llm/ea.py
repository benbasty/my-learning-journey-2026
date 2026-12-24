REQUIRED_FIELDS = ["id", "new", "attended", "rating", "feedback"]
RATING_MIN = 1
RATING_MAx = 5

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

# step 14 id type check