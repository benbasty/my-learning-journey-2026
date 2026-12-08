#basic arithmetic
a = 15
b = 4

print(a+b)
print(a-b)
print(a*b)
print(a/b)

#percentage calculation
price = 500
discount = 15

discount_amount = price * (15 / 100)
final_price = price - discount_amount
print(final_price)

# Algebra using variables
x = 5
result = 2 * x * 7

print(result)

# Write a Python function that accepts a price and a discount percentage, then returns the final price.
def calculate_discount(price, discount):
    return price - (price * (discount/100))

print(calculate_discount(500, 20))
