# Build a reusable Python program that calculates attendance status, revenue, profit and profit margin for a Zumba session.
print("ENERGICMOVE CLASS CALCULATOR")
print("\n")
# Collect user inputs
participants = int(input("Enter participants: "))
price = int(input("Enter session price: "))
cost = int(input("Enter studio cost: "))
print("\n")
print("============================")
print("  CLASS PERFORMANCE REPORT")
print("============================")

def calculate_revenue(participants, price):
    return participants * price
def calculate_profit(revenue, cost):
    return revenue - cost
def calculate_margin(profit, revenue):
    if revenue == 0:
        return 0
    return (profit / revenue) * 100
def classify_attendance(participants):
    if participants == 0:
        return "No participants"
    elif participants < 10:
        return "Low attendance"
    elif participants <= 19:
        return "Normal attendance"
    else:
        return "High attendance"

print(f"Participants: {participants}")
print(f"Attendance: {classify_attendance(participants)}")
revenue = calculate_revenue(participants, price)
print(f"Revenue: {revenue:.2f} RMB")
print(f"Studio cost: {cost:.2f} RMB")
profit = calculate_profit(revenue, cost)
print(f"Profit: {profit:.2f} RMB")
margin = calculate_margin(profit, revenue)
print(f"Profit margin: {margin:.2f}%")
print("============================")