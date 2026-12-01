#displaying attendance from five different classes with a loop
attendance = [12, 15, 8, 20, 17]
for participants in attendance:
    print(participants)

# The accumulator pattern
# Suppose you want to calculate total attendance across five classes.
total = 0
for participants in attendance:
    total = total + participants
    # total += participants
print(total)

newtotal = sum(attendance)
print(newtotal)

# The range() function
# Sometimes you want to repeat an operation a specific number of times.

for i in range(5):
    print(i)
# 0 1 2 3 4

# The stop value is excluded, just as it is with slicing.
for i in range(1, 6):
    print(i)
# 1 2 3 4 5

# You can also define a step
for i in range(0, 10, 2):
    print(i)
# 0 2 4 6 8

# range(5, 0, -1)
# 5 4 3 2 1

# Combining loops and conditions
# Let's count how many classes had fewer than 10 participants.
attendance = [12, 8, 15, 7, 20]
low_attendance_count = 0
for participants in attendance:
    if participants <= 10:
        low_attendance_count += 1
print(low_attendance_count)

# combine with for loops and conditions with functions
def count_low_attendance(attendance):
    count = 0
    for participants in attendance:
        if participants <= 10:
            count += 1
    return count

result = count_low_attendance([12, 8, 15, 7, 20])
print(result)

#Building new lists with loops
# Suppose we want to calculate revenue for every class.

attendance = [12, 15, 8]
price = 78
revenues = []

for participants in attendance:
    revenue = participants * price
    revenues.append(revenue)

print(revenues)
# This pattern is called data transformation. You take an existing collection, process each element and create a new collection.


