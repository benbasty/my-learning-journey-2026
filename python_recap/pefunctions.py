# Exercise 1: Basic functions
def say_hello():
    print("Hello, Python!")
def greet(name):
    print(f"Hello {name}!")
def introduce(name, age):
    print(f"Hello everyone. This is {name} and he is {age} years old!")
say_hello()
greet("Ben")
introduce("Ben", 39)

# Exercise 2: Mathematical functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def square(x):
    return x ** 2

def calculate_percentage(number, percentage):
    return number * (percentage / 100)

result_add = add(12, 8)
result_subtract = subtract(30, 12)
result_multiply = multiply(7, 6)
result_square = square(9)
result_percentage = calculate_percentage(200, 15)

print(result_add)
print(result_subtract)
print(result_multiply)
print(result_square)
print(result_percentage)

# Exercise 3: Translate mathematics into Python
def f(x):
    return (3 * x) + 2
def g(x):
    return (x ** 2) - 1

result_1 = f(5)
result_2 = g(4)
result_3 = g(f(2))
result_4 = f(g(2))

print(result_1)
print(result_2)
print(result_3)
print(result_4)

# Exercise 4: Functions with conditions
def classify_attendance(participants):
    if participants < 10:
        return "Low attendance"
    elif participants <= 19:
        return "Normal attendance"
    else:
        return "High attendance"
print(classify_attendance(8))
print(classify_attendance(9))
print(classify_attendance(10))
print(classify_attendance(15))
print(classify_attendance(19))
print(classify_attendance(20))
print(classify_attendance(25))

# Exercise 5: Multiple parameters and Boolean logic
def can_attend(age, registered = True, paid = True):
    return age >= 18 and registered and paid

print(can_attend(25, True, True))
print(can_attend(16, True, True))
print(can_attend(25, False, True))
print(can_attend(25, True, False))

def can_attend(age, registered=False, paid=False):
    return age >= 18 and registered and paid
can_attend(25)
can_attend(25, True)
can_attend(25, True, True)

def square(x):
    return x * x

result = square(5)
print("Calculation completed")
print(result)

def validate_inputs(participants, price, cost):
    return participants >= 0 and price >= 0 and cost >= 0
print(validate_inputs(15, 78, 250))
print(validate_inputs(-5, 78, 250))
print(validate_inputs(15, -78, 250))
print(validate_inputs(0, 78, 250))