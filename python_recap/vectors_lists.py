# vector addition
# This function adds two vectors component by component
def vector_add(a, b): #defines a function that takes two lists(vectors) a and b
    result = [] #creates an empty list to store an output vector
    for i in range(len(a)): #loop over indices 0, 1, 2 .... up to len(a) - 1
        result.append(a[i] + b[i]) #at each index add the corresponding components and add the sum to result
    return result

a = [1, 2, 3]
b = [4, 5, 6]

print(vector_add(a, b))

# Scalar multiplication
def scalar_multiply(vector, scalar):
    result = []
    for value in vector:
        result.append(value * scalar)
    return result

print(scalar_multiply([2, 4, 6], 3))

# Vector magnitude
def vector_magnitude(vector):
    total = 0
    for value in vector:
        total += value ** 2
    return total ** 0.5
print(vector_magnitude([3, 4]))

# Implementing a dot product
def dot_product(a, b):
    total = 0
    for i in range(len(a)):
        total += a[i] * b[i]
    return total
print(dot_product([1, 2, 3], [4, 5, 6]))