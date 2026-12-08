import json
student = {
    "name": "Alex",
    "age": 19,
    "registered": True,
    "balance": 1500.0
}
# accessing student values
print(student["name"])
print(student["age"])
print(student["registered"])
print(student["balance"])

#modifying student values
student["age"] = 20
print(student["age"])

# Add a new key-value pair
student["status"] = "Active"
print(student["status"])

# Remove a key-value pair
student.pop("balance") #del student["balance"]
print(student.get("balance"))

class_record = {
    "participants": 12,
    "price": 78
}
class_record["participants"] = 15
class_record["cost"] = 250
class_record.pop("price")

# Checking whether a key exists
if "registered" in student:
    print("Registration information exists")

# using the in operator
print("name" in student) #returns True

# to check whether a value exists
print("Alex" in student.values()) #returns True

# Iterating through dictionaries
for key in student:
    print(key)
for value in student.values():
    print(value)

# Iterate through both keys and values
for key, value in student.items():
    print(f"{key}: {value}")

# List of dictionaries
classes = [
    {
        "id": 1,
        "participants": 12,
        "price": 78,
        "cost": 250
    },
    {
        "id": 2,
        "participants": 8,
        "price": 78,
        "cost": 250
    },
    {
        "id": 3,
        "participants": 28,
        "price": 78,
        "cost": 250
    }
]

# Access a specific record in the list of dictionaries
print(classes[0])
# Access a specific value inside a record
print(classes[0]["participants"])
# Iterate through every class
for class_record in classes:
    print(class_record["participants"])
# Calculate revenue for every class
def calculate_revenue(participants, price):
    return participants * price
for class_record in classes:
    revenue = calculate_revenue(class_record["participants"], class_record["price"])
    print(f"Revenue: {revenue:.2f} RMB")

# Nested dictionaries and collections
# A dictionary can contain another dictionary or a list.
superStudent = {
    "name": "Alex",
    "membership": {
        "type": "Monthly",
        "active": True
    },
    "attendance": [12, 15, 18]
}

# Accessing nested information
print(superStudent["attendance"])
print(superStudent["membership"]["type"])
print(superStudent["attendance"][0])

# Functions that return dictionaries
def analyze_class(participants, price, cost):
    revenue = participants * price
    profit = revenue - cost
    return {
        "participants": participants,
        "revenue": revenue,
        "cost": cost,
        "profit": profit

    }
result = analyze_class(15, 78, 250)
print(result["profit"])

json_text = json.dumps(student)
print(json_text)
student_data = json.loads(json_text)
print(student_data)