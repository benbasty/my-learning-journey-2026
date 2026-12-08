# EnergicMove Weekly Class Analytics V1.0

attendance = [12, 8, 15, 20, 10]
price = 78
studio_cost = 250

def calculate_revenue(participants, price):
    return participants * price

def calculate_profit(revenue, cost):
    return revenue - cost

def calculate_margin(profit, revenue):
    if revenue == 0:
        return 0
    return (profit / revenue) * 100

def classify_attendance(participants):
    if participants < 10:
        return "Low attendance"
    elif participants <= 19:
        return "Normal attendance"
    else:
        return "High attendance"

def calculate_total_attendance(attendance):
    total = 0
    for participants in attendance:
        total += participants
    return total

def calculate_average_attendance(attendance):
    if len(attendance) == 0:
        return 0
    else:
        return calculate_total_attendance(attendance) / len(attendance)

def calculate_weekly_revenues(attendance, price):
    revenues = []
    for participants in attendance:
        revenues.append(calculate_revenue(participants, price))
    return revenues

def calculate_weekly_profits(revenues, cost):
    profits = []
    for revenue in revenues:
        profits.append(calculate_profit(revenue, cost))
    return profits

def count_low_attendance(attendance):
    count = 0
    for participants in attendance:
        if classify_attendance(participants) == "Low attendance":
            count += 1
    return count

revenues = calculate_weekly_revenues(attendance, price)
profits = calculate_weekly_profits(revenues, studio_cost)
total_classes = len(attendance)
total_attendance = calculate_total_attendance(attendance)
average_attendance = calculate_average_attendance(attendance)
highest_attendance = max(attendance, default=0)
lowest_attendance = min(attendance, default=0)
low_attendance_classes = count_low_attendance(attendance)
total_revenue = sum(revenues)
total_studio_cost = total_classes * studio_cost
total_profit = sum(profits)
profit_margin = calculate_margin(total_profit, total_revenue)

print("================================")
print("ENERGICMOVE WEEKLY ANALYTICS")
print("================================")
print()
print("CLASS PERFORMANCE")
print()
if not attendance:
    print("No classes this week.")
    print()

for i in range(len(attendance)):
    print(f"Class {i + 1}: {attendance[i]} participants")
    print(f"Revenue: {revenues[i]:.2f} RMB")
    print(f"Profit: {profits[i]:.2f} RMB")
    print()
print("================================")
print("WEEKLY SUMMARY")
print("================================")
print(f"Total classes: {total_classes}")
print(f"Total attendance: {total_attendance}")
print(f"Average attendance: {average_attendance:.2f}")
print(f"Highest attendance: {highest_attendance}")
print(f"Lowest attendance: {lowest_attendance}")
print(f"Low attendance classes: {low_attendance_classes}")
print()
print(f"Total revenue: {total_revenue:.2f} RMB")
print(f"Total studio cost: {total_studio_cost:.2f} RMB")
print(f"Total profit: {total_profit:.2f} RMB")
print(f"Profit margin: {profit_margin:.2f}%")
print("================================")