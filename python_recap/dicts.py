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
        student_names.append(student)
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
# Return a list containing all values with the highest frequency, provided that frequency is greater than one.
numbers = [5, 10, 5, 20, 10, 5, 15]
def count_frequency(numbers):
    frequencies = {}
    for number in numbers:
        if number in frequencies:
            frequencies[number] += 1
        else:
            frequencies[number] = 1
    return frequencies

def find_modes(numbers):
    modes = []
    if not numbers:
        return []
    frequencies = count_frequency(numbers)
    highest_frequency_value = max(frequencies.values())
    if highest_frequency_value <= 1:
        return []
    for value in frequencies:
        count = frequencies[value]
        if count == highest_frequency_value:
            modes.append(value)
    return modes

print(find_modes(numbers))

