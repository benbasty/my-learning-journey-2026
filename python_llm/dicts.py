# Exercise 1: Dictionary manipulation
student = {
    "name": "Alex",
    "age": 28,
    "registered": True,
    "balance": 156
}
# 1. Print the student's name
print(student["name"])
# 2. Print the balance
print(student["balance"])
# 3. Change the age to 29
student["age"] = 29
# 4. Add a key called "membership" with the value "Monthly"
student["membership"] = "monthly"
# 5. Add a key called "paid" with the value True
student["paid"] = True
# 6. Remove the "balance" key
student.pop("balance")
# 7. Safely access the missing "email" key using "Not provided" as the default
print(student.get("email", "Not provided"))
# 8. Check whether "registered" exists
print("registered" in student)
# 9. Print all keys and all values.
for key in student:
    print(key)
for value in student.values():
    print(value)
# 10. Iterate through the dictionary and print every key-value pair
for key, value in student.items():
    print(f"{key}: {value}")

# Exercise 2: Lists of dictionaries
students = [
    {"name": "Alex", "age": 28, "paid": True},
    {"name": "Sarah", "age": 35, "paid": False},
    {"name": "David", "age": 22, "paid": True},
    {"name": "Emma", "age": 17, "paid": True}
]

# Return a list containing all student names.
def get_student_names(students):
    student_names = []
    for student in students:
        student_names.append(student["name"])
    return student_names

# Return the number of students who have paid.
def count_paid_students(students):
    count = 0
    for student in students:
        if student["paid"] == True:
            count += 1
    return count

# Return a list of student names for students who are at least 18 years old and have paid.
def get_eligible_students(students):
    eligible_students = []
    for student in students:
        if student["age"] >= 18 and student["paid"] == True:
            eligible_students.append(student["name"])
    return eligible_students

# Exercise 3: Frequency counting
numbers = [5, 10, 5, 20, 10, 5, 15]
def count_frequency(numbers):
    frequencies = {}
    for number in numbers:
        if number in frequencies:
            frequencies[number] += 1
        else:
            frequencies[number] = 1
    return frequencies

# Return a list containing all values with the highest frequency, provided that frequency is greater than one.
# Return an empty list if the input is empty or no value repeats.

def find_modes(numbers):
    if not numbers:
        return []

    frequencies = count_frequency(numbers)
    highest_frequency = max(frequencies.values()) #the largest count

    if highest_frequency <= 1:
        return []

    modes = []
    for value in frequencies: # check every value's count
        if frequencies[value] == highest_frequency:
            modes.append(value)
    return modes

print(find_modes(numbers))
print(find_modes([1, 1, 2, 2, 3]))
print(find_modes([1, 2, 3]))
print(find_modes([]))

# Exercise 4: Statistical functions
def calculate_mean(numbers):
    if not numbers:
        return None
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)

def calculate_median(numbers):
    if not numbers:
        return None
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2
    if n % 2 == 1:
        return sorted_numbers[middle]
    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2

def calculate_range(numbers):
    if not numbers:
        return None
    return max(numbers) - min(numbers)

def calculate_variance(numbers):
    if not numbers:
        return None
    mean = calculate_mean(numbers)
    total = 0
    for number in numbers:
        difference = number - mean
        total += difference ** 2
    return total / len(numbers)

def calculate_std(numbers):
    variance = calculate_variance(numbers)
    if variance is None:
        return None
    return variance ** 0.5

print(calculate_mean([2, 4, 6, 8, 10]))
print(calculate_mean([5]))
print(calculate_mean([5, 5, 5]))
print(calculate_mean([]))

print(calculate_median([9, 3, 15, 6, 12]))
print(calculate_median([5]))
print(calculate_median([5, 5, 5]))
print(calculate_median([]))

print(calculate_range([8, 25, 12, 17, 10]))
print(calculate_range([5]))
print(calculate_range([5, 5, 5]))
print(calculate_range([]))

print(calculate_variance([2, 4, 6, 8, 10]))
print(calculate_variance([5]))
print(calculate_variance([5, 5, 5]))
print(calculate_variance([]))

print(calculate_std([2, 4, 6, 8, 10]))
print(calculate_std([5]))
print(calculate_std([5, 5, 5]))
print(calculate_std([]))

# Exercise 5: Functions returning structured results
def analyze_dataset(numbers):
    if not numbers:
        return {
            "count":    0,
            "mean":     None,
            "median":   None,
            "minimum":  None,
            "maximum":  None,
            "range":    None,
            "variance": None,
            "std":      None,
        }

    minimum = min(numbers)
    maximum = max(numbers)

    return {
        "count": len(numbers),
        "mean": calculate_mean(numbers),
        "median": calculate_median(numbers),
        "minimum": minimum,
        "maximum": maximum,
        "range": maximum - minimum,
        "variance": calculate_variance(numbers),
        "std": round(calculate_std(numbers), 2),
    }

def display_dataset_result(result):
    for key, value in result.items():
        print(f"{key}: {value}")

# test
numbers = [10, 12, 14, 16, 18]
result = analyze_dataset(numbers)
display_dataset_result(result)

# Exercise 6: First structured document processor

documents = [
    {
        "id": 1,
        "text": "Dance improves fitness.",
        "category": "fitness",
        "embedding": [0.9, 0.8, 0.2]
    },
    {
        "id": 2,
        "text": "Databases store information.",
        "category": "technology",
        "embedding": [0.1, 0.2, 0.9]
    },
    {
        "id": 3,
        "text": "Exercise supports health.",
        "category": "fitness",
        "embedding": [0.8, 0.9, 0.1]
    }
]

def filter_by_category(documents, category):
    matches = []
    for document in documents:
        if document["category"] == category:
            matches.append(document)
    return matches

def get_document_by_id(documents, document_id):
    for document in documents:
        if document["id"] == document_id:
            return document
    return None

def get_embedding_dimensions(documents):
    dimensions = {}
    for document in documents:
        dimensions[document["id"]] = len(document["embedding"])
    return dimensions


print(calculate_median([9, 3, 15, 6, 12])) #result: 9
print(calculate_median([20, 5, 10, 15])) #result: 12.5
print(calculate_median([10, 20])) #result: 15
print(calculate_median([5, 5, 5, 5])) #result: 5.0
print(calculate_median([5])) #result: 5
print(calculate_median([])) #result: None

# Include a test with the original students dataset and an empty list.
print(get_student_names(students)) #Result: ['Alex', 'Sarah', 'David', 'Emma']
print(get_student_names([])) #Result: []