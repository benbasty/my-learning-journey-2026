# relative frequency
def relative_frequency(count, total):
    if total <= 0:
        raise ValueError("Total must be positive")

    if count < 0 or count > total:
        raise ValueError("Invalid count")

    return count / total

# Complementary probability
def complement_probability(probability):
    if not 0 <= probability <= 1:
        raise ValueError("Probability must be between 0 and 1")

    return 1 - probability

# Conditional probability using counts
def conditional_probability(joint_count, condition_count):
    if condition_count <= 0:
        raise ValueError("Condition count must be positive")

    if joint_count < 0 or joint_count > condition_count:
        raise ValueError("Invalid joint count")

    return joint_count / condition_count

# Floating-point precision

# For validating a probability distribution
probabilities = {
    "a": 1 / 3,
    "b": 1 / 3,
    "c": 1 / 3
}
import math
total_probability = sum(probabilities.values())

# The correct approach is to preserve numerical precision internally and round only when presenting results.
probability = 1 / 3

print(relative_frequency(6, 10))
print(relative_frequency(3, 10))
print(relative_frequency(1, 10))
print(complement_probability(0.75))
result = conditional_probability(30, 40)
print(result)
assert math.isclose(total_probability, 1.0)
print(f"{probability:.2f}") #0.33
print(f"{probability:.2%}") #33.33%