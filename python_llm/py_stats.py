# Mean
def calculate_mean(numbers):
    if not numbers:
        return None
    total = 0

    for number in numbers:
        total += number
    return total / len(numbers)

# Median
# numbers = [15, 8, 20, 12, 10]
# sorted_numbers = sorted(numbers)
# sorted() creates a new sorted list. The original remains unchanged.
# numbers.sort() Modifies the original list in place and returns None.

def calculate_median(numbers):
    if not numbers:
        return None

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2

    if n % 2 == 1: #Odd length
        return sorted_numbers[middle]

    return ( #Even length
        sorted_numbers[middle - 1]
        + sorted_numbers[middle]
    ) / 2

# Frequency counting using dictionaries
numbers = [10, 12, 10, 15, 12, 10]
def count_frequency(numbers):
    frequencies = {}
    for number in numbers:
        if number in frequencies:
            frequencies[number] += 1
        else:
            frequencies[number] = 1
    return frequencies

# Variance
def calculate_variance(numbers):
    if not numbers:
        return None
    mean = calculate_mean(numbers)
    total = 0
    for number in numbers:
        difference = number - mean
        squared_difference = difference ** 2
        total += squared_difference
    return total / len(numbers)

# Standard deviation
def calculate_standard_deviation(numbers):
    variance = calculate_variance(numbers)
    if variance is None:
        return None
    return variance ** 0.5