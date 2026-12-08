# Exercise 1: List manipulation
attendance = [12, 8, 15, 20, 10]
# Let's print the first element
print(attendance[0])
# Let's print the last element using negative indexing
print(attendance[-1])
# Let's print the middle three elements using slicing
print(attendance[1:4])
# Let's change the second element from 8 to 11
attendance[1] = 11
# Let's append 25
attendance.append(25)
# Let's remove the value 15
attendance.remove(15)
# Let's print the final list
print(attendance)
# Let's print the number of elements
print(len(attendance))
# Let's print the minimum and maximum attendance
print(min(attendance))
print(max(attendance))
# Let's print the total attendance
print(sum(attendance))


# Exercise 2: For loops
# Let's print every element in [10, 20, 30, 40, 50]
for number in [10, 20, 30, 40, 50]:
    print(number)
# Let's print the numbers 1 through 10 using range()
for i in range(1, 11):
    print(i)
# Let's print the even numbers from 2 through 20
for number in range(2, 21):
    if number % 2 == 0:
        print(number)
# Let's print the square of every number in [2, 4, 6, 8]
for number in [2, 4, 6, 8]:
    print(number ** 2)

# Exercise 3: Accumulation
numbers = [5, 10, 15, 20, 25]
def calculate_sum(numbers):
    total = 0
    for number in numbers:
        total += number
    return total
def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    else:
        return calculate_sum(numbers) / len(numbers)
# Let's test the functions with the original list, [10, 20] and []
print(calculate_sum(numbers))
print(calculate_average(numbers))
print(calculate_sum([10, 20]))
print(calculate_average([10, 20]))
print(calculate_sum([]))
print(calculate_average([]))

# Exercise 4: Conditions inside loops
attendance = [8, 12, 20, 7, 15, 25, 9]

def count_low_attendance(attendance):
    low_attendance_count = 0
    for students in attendance:
        if students < 10:
            low_attendance_count += 1
    return low_attendance_count

def filter_high_attendance(attendance):
    high_attendance_list = []
    for students in attendance:
        if students >= 20:
            high_attendance_list.append(students)
    return high_attendance_list

# Exercise 5: Vector operations
def vector_add(a, b):
    if len(a) != len(b):
        return None
    result = []
    for i in range(len(a)):
        result.append(a[i] + b[i])
    return result

a = [2, 3]
b = [4, 5]
print(vector_add(a, b))

def vector_subtract(a, b):
    if len(a) != len(b):
        return None
    result = []
    for i in range(len(a)):
        result.append(a[i] - b[i])
    return result

a = [8, 6]
b = [3, 2]
print(vector_subtract(a, b))

def scalar_multiply(vector, scalar):
    result = []
    for value in vector:
        result.append(value * scalar)
    return result
vector = [2, 5]
scalar = 3
print(scalar_multiply(vector, scalar))

def vector_magnitude(vector):
    result = 0
    for value in vector:
        result += value ** 2
    return result ** 0.5
vector = [6, 8]
print(vector_magnitude(vector))

def dot_product(a, b):
    if len(a) != len(b):
        return None
    result = 0
    for i in range(len(a)):
        result += a[i] * b[i]
    return result
a = [2, 3]
b = [4, 5]
print(dot_product(a, b))
# checking wether whether vectors's lengths match otherwise return None
print(vector_add([1, 2], [3, 4, 5]))

# Exercise 6: My first embedding comparison
dance = [0.9, 0.8, 0.2]
fitness = [0.8, 0.9, 0.1]
database = [0.1, 0.2, 0.9]

dance_fitness_score = dot_product(dance, fitness)
dance_database_score = dot_product(dance, database)
print(f"The dance fitness score is: {dance_fitness_score:.2f}")
print(f"The dance database score is: {dance_database_score:.2f}")

if dance_fitness_score > dance_database_score:
    print("Result: Fitness has the higher dot product with Dance.")
elif dance_fitness_score < dance_database_score:
    print("Result: Database has the higher dot product with Dance.")
else:
    print("Result: Both scores are equal.")

print(vector_add([3, 5, 7], [2, 6]))
print(vector_subtract([2, 8, 4], [3, 5]))
print(dot_product([8, 5], [1, 9, 3]))

def normalize_vector(vector):
    magnitude = vector_magnitude(vector)
    if magnitude == 0:
        return None
    result = []
    for component in vector:
        result.append(component / magnitude)
    return result


print(normalize_vector([3, 4]))
print(normalize_vector([0, 5]))
print(normalize_vector([0, 0]))