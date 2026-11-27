
print("Welcome to Zumba Registration!")

# Collect information
age = int(input("Enter your age: "))
registered = input("Are you registered? yes/no: ").lower()
paid = input("Have you paid? yes/no: ").lower()
is_full = input("Is the class full? yes/no: ").lower()

# Convert text answers into Boolean values
registered = registered == "yes"
paid = paid == "yes"
is_full = is_full == "yes"

# Check eligibility
if (age < 18):
    print("You must be at least 18 years old.")
elif (is_full == "yes"):
    print("The class is full.")
elif ((registered == "no" and paid == "no") or (registered == "yes" and paid == "no") or (registered == "no" and paid == "yes")):
    print("Please complete registration and payment.")
else:
    print("Registration confirmed!")
    print("Welcome to class!")
