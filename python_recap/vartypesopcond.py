# print("Hello, I'm Back")
# #The print() function tells Python to display something.
# print("I am learning Python")
# print(10)
# print(10 + 5)
# print("My first Python lesson")
# # Text goes inside quotation marks.
# # Numbers don't need quotation marks.
# # Python can calculate mathematical expressions.

# # A variable is a named place where u can store information
# age = 39
# name = "Ben"
# height = 179
# print(name)
# print(age)
# print(height)
# # The = symbol is called the assignment operator.
# # It means: assign the value on the right to the variable on the left.

# score = 100
# score = 150

# print(score)

# # the result will be 150 because the second assignment replaces the previous value.

# # Python is case-sensitive.

# age = 39
# Age = 40

# print(age)  # 39
# print(Age)  # 40

# # data types
# # int, float, bool, str

# age = 39
# weight = 75.5
# name = "Ben"
# is_learning = True

# # You can ask Python what type of data a variable contains using type()
# print(type(age))
# print(type(weight))
# print(type(name))
# print(type(is_learning))

# # Arithmetic operators

# # Addition
# # Subtraction
# # Multiplication
# # Division
# # Floor division
# # Modulo (remainder)
# # Exponent

# # Floor division returns the whole-number portion of the division, rounding down.
# print(11 // 2)

# # Modulo returns the remainder. This is useful when checking whether a number is even or odd.
# print (10 % 2)
# # if the remainder is 0, the number 10 is even, else it is odd.

# # Working with variables and calculations

# #Imagine you run a Zumba class.
# #You have 18 participants, and each participant pays ¥78.
# #You want to calculate your total revenue.

# participants = 18
# price_per_person = 78
# revenue = participants * price_per_person
# print(revenue)

# venue_cost = 200
# profit = revenue - venue_cost
# print(profit)

# # Getting information from the user
# # we use input() to get information from the user

# name = input("What is your name? ")

# print("Hello", name)

# # input always return a string
# # so you need to convert the input.

# age = int(input("Enter your age: "))

# print(age + 1)

# # For decimal numbers, use float()
# price = float(input("Enter product price: "))

# print(price)

# # String formatting with f-strings
# #This is a cleaner way to combine text and variables.

# name = "Ben"
# age = 39
# print(f"My name is {name} and my age is {age}")

# # The f before the quotation marks allows you to insert variables inside {}.

# # coding exercise

# name = "Ben"
# print(name)
# age = 39
# print(age)
# print(25+37)
# print(100-35)
# a = 12
# b = 8
# result = a * b
# print(result)
# height = 178.00
# is_learning = True
# print(type(name))
# print(type(age))
# print(type(height))
# print(type(is_learning))
# print(17/3)
# print(17//3)
# print(17%3)
# print(5**3)
# print(240 * (15/100))
# userName = input("Enter your name! ")
# print("Hello " + userName)
# userAge = int(input("Enter your age! "))
# print("Your age + 5 is " + userAge)
# product_price = float(input("Enter product price! "))
# print("Your product price is " + product_price)

# zumba_session_participants = 20
# zumba_session_price = 78
# zumba_session_revenue = zumba_session_participants * zumba_session_price
# studio_cost = 250
# zumba_session_profit = zumba_session_revenue - studio_cost
# total_revenue_tenth_percentage = zumba_session_revenue * (10 / 100)
# print(f"Revenue: {zumba_session_revenue}, Remaining amount: {zumba_session_profit}")

# age = int(input("Enter your age: "))
# print(f"In 10 years you will be {age + 10} years old")
# number = int(input("Enter a number: "))
# number_percentage = float(number * (15 / 100))
# print(f"15% of the number {number} is {number_percentage}")

score = 75
print(score >= 60)

age = 20
if (age >= 18):
    print("Eligible")
else:
    print("Not Eligible")

temperature = 35
if (temperature > 30):
    print("Hot")

balance = 100
if (balance >= 50):
    print("Sufficient Balance")
else:
    print("Insufficient Balance")

score = 85
if (score >= 90):
    print("Excellent")
elif (score >= 75):
    print("Good")
elif (score >= 60):
    print("Average")
else:
    print("Needs improvement")

participants = 8
if (participants < 10):
    print("Low attendance")
elif (participants == 10 and participants <= 19):
    print("Normal attendance")
else:
    print("High attendance")

# A participant is eligible if they are registered AND have paid.
# Create two Boolean variables and test the condition.

registered = True
paid = True
if(registered and paid):
    print("Eligible")

availableTuesday = True
availableThursday = False
if (availableTuesday or availableThursday):
    print("Can attend")

isFull = False
if not isFull:
    print("Spaces are Available")

if (age >= 18):
    print('Eligible')

age = 25
print(age + 5)

if score > 60:
    print()

