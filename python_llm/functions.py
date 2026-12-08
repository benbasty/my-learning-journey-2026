def classify_score(score):
    if score >= 90:
        return "Excellent"
    elif score >= 75:
        return "Good"
    elif score >= 60:
        return "Average"
    else:
        return "Needs Improvement"
result = classify_score(85)
print(result)

#you can assign a default value to a parameter
def calculate_revenue(partipants, price=78):
    return partipants * price
print(calculate_revenue(10))
print(calculate_revenue(10, 100))

#variable scope
def calculate_total(a, b):
    total = a + b
    return total

result = calculate_total(3, 5)
print(result)

def get_revenue(students, class_fee):
    return students * class_fee
def get_profit(total_revenue, studio_cost):
    return total_revenue - studio_cost
total_revenue = get_revenue(12, 78)
profit = get_profit(total_revenue, 165)

print(f"Revenue: {total_revenue}")
print(f"Profit: {profit}")
