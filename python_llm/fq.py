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
    frequencies = count_frequency(numbers)
    highest_frequency_value = max(frequencies.values())
    modes = []
    for value in frequencies:
        if frequencies[value] == highest_frequency_value:
            modes.append(value)
    return modes

print(count_frequency(numbers))
print(find_modes(numbers))
