# Bug 1: Missing dictionary key (The intended output is "Not provided" when the email is missing.)
student = {
    "name": "Alex",
    "age": 28
}

print(student.get("email", "Not provided"))


# Bug 2: Incorrect iteration (The intended output is: name Alex age 28)
student = {
    "name": "Alex",
    "age": 28
}

for key, value in student.items():
    print(key, value)

# Bug 3: Missing nested access (The intended output is True)
student = {
    "name": "Alex",
    "membership": {
        "type": "Monthly",
        "active": True
    }
}

print(student["membership"]["active"])

# Bug 4: Incorrect median (The intended output is 9. Fix the sorting problem and ensure your function also handles even-length and empty datasets.)
def calculate_median(numbers):
    if not numbers:
        return None
    ordered = sorted(numbers)
    n = len(ordered)
    middle = n // 2
    if n % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


print(calculate_median([9, 3, 15, 6, 12]))

# Bug 5: Incorrect variance formula (Explain why the result is mathematically wrong and correct the formula. Handle an empty input as well.)

def calculate_variance(numbers):
    if not numbers:
        return None
    mean = calculate_mean(numbers)
    total = 0
    for number in numbers:
        difference = number - mean
        total += difference ** 2
    return total / len(numbers)

# Bug 6: Unintended dictionary mutation (The intended output is 12. Explain why the current program displays 20.)
original = {
    "participants": 12,
    "price": 78
}

updated = original.copy()
updated["participants"] = 20
print(original["participants"])

# Bug 7: Unsafe default value (The intended output is False.)
def check_payment(student):
    return student.get("paid", False)


student = {
    "name": "Alex"
}

print(check_payment(student))

