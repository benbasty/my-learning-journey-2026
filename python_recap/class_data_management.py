# dataset
classes = [
    {
        "id": 1,
        "day": "Monday",
        "type": "Public",
        "participants": 12,
        "price": 78,
        "cost": 250
    },
    {
        "id": 2,
        "day": "Tuesday",
        "type": "Public",
        "participants": 8,
        "price": 78,
        "cost": 250
    },
    {
        "id": 3,
        "day": "Wednesday",
        "type": "Corporate",
        "participants": 20,
        "price": 100,
        "cost": 300
    },
    {
        "id": 4,
        "day": "Thursday",
        "type": "Public",
        "participants": 15,
        "price": 78,
        "cost": 250
    },
    {
        "id": 5,
        "day": "Saturday",
        "type": "Workshop",
        "participants": 25,
        "price": 88,
        "cost": 400
    }
]

# existing functions reuse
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

def validate_inputs(participants, price, cost):
    return participants >= 0 and price >= 0 and cost >= 0

def calculate_mean(numbers):
    if not numbers:
        return None
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)

def calculate_median(numbers):
    if not numbers:
        return None
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2
    if n % 2 == 1:
        return sorted_numbers[middle]
    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2

def calculate_variance(numbers):
    if not numbers:
        return None
    mean = calculate_mean(numbers)
    total = 0
    for number in numbers:
        difference = number - mean
        total += difference ** 2
    return total / len(numbers)

def calculate_std(numbers):
    variance = calculate_variance(numbers)
    if variance is None:
        return None
    return variance ** 0.5

# Implement record validation
def validate_class(record):
    required_keys = ["id", "day", "type", "participants", "price", "cost"]

    for key in required_keys:
        if key not in record:
            return False

    return validate_inputs(record["participants"], record["price"], record["cost"]
)

# Implement individual record analysis
def analyze_class(record):

    if not validate_class(record):
        return None

    result = record.copy()
    result["revenue"] = calculate_revenue(record["participants"], record["price"])
    result["profit"]  = calculate_profit(result["revenue"], record["cost"])
    result["margin"]  = calculate_margin(result["profit"], result["revenue"])
    result["attendance_status"] = classify_attendance(record["participants"])

    return result

# Process the collection
def analyze_all_classes(classes):
    valid_record = []
    skipped_record = []
    for record in classes:
        result = analyze_class(record)
        if result is None:
            skipped_record.append(record.get("id", "id missing"))
        else:
            valid_record.append(result)
    if skipped_record:
        print(f"Skipped {len(skipped_record)} invalid record(s)")
    else:
        print(f"All {len(valid_record)} record(s) valid.")
    return valid_record


# Implement filtering and searching
def filter_by_type(classes, class_type):
    matches = []
    for record in classes:
        if record["type"] == class_type:
            matches.append(record)
    return matches

def find_class_by_id(classes, class_id):
    for record in classes:
        if record["id"] == class_id:
            return record
    return None

def find_most_profitable_class(classes):
    best = None
    for record in classes:
        if best is None or record["profit"] > best["profit"]:
            best = record
    return best

# Create a statistical summary
def generate_summary(classes):
    attendance = []
    total_revenue = 0
    total_cost = 0
    total_profit = 0

    for single_class in classes:

        attendance.append(single_class["participants"])
        total_revenue += single_class["revenue"]
        total_cost += single_class["cost"]
        total_profit += single_class["profit"]

    return {
        "total_classes":      len(classes),
        "total_attendance":   sum(attendance),
        "average_attendance": calculate_mean(attendance),
        "median_attendance":  calculate_median(attendance),
        "attendance_std":     calculate_std(attendance),
        "highest_attendance": max(attendance, default=None),
        "lowest_attendance":  min(attendance, default=None),
        "total_revenue":      total_revenue,
        "total_cost":         total_cost,
        "total_profit":       total_profit,
        "profit_margin":      calculate_margin(total_profit, total_revenue),
    }

# Group classes by type
def summarize_by_type(classes):
    summary = {}

    for single_class in classes:
        class_type = single_class["type"]

        if class_type not in summary:
            summary[class_type] = {
                "classes":    0,
                "attendance": 0,
                "revenue":    0,
                "profit":     0,
            }

        summary[class_type]["classes"] += 1
        summary[class_type]["attendance"] += single_class["participants"]
        summary[class_type]["revenue"] += single_class["revenue"]
        summary[class_type]["profit"] += single_class["profit"]

    return summary
# format statistic
def format_statistic(value):
    if value is None:
        return "N/A"

    return f"{value:.2f}"
# output
def print_final_report(classes):
    # Validation
    analyzed = analyze_all_classes(classes)
    invalid_count = len(classes) - len(analyzed)

    # Aggregations
    summary = generate_summary(analyzed)
    by_type = summarize_by_type(analyzed)
    top     = find_most_profitable_class(analyzed)

    # Header
    print("==================================")
    print(" ENERGICMOVE CLASS DATA SYSTEM")
    print("==================================")
    print()

    # Weekly performance
    print("WEEKLY PERFORMANCE")
    print()
    print(f"Valid classes: {summary['total_classes']}")
    print(f"Invalid records skipped: {invalid_count}")
    print(f"Total attendance: {summary['total_attendance']}")
    print(f"Average attendance: {format_statistic(summary['average_attendance'])}")
    print(f"Median attendance: {format_statistic(summary['median_attendance'])}")
    print(f"Attendance std: {format_statistic(summary['attendance_std'])}")
    print(f"Highest attendance: {summary['highest_attendance']}")
    print(f"Lowest attendance: {summary['lowest_attendance']}")
    print()
    print(f"Total revenue: {format_statistic(summary['total_revenue'])} RMB")
    print(f"Total cost: {format_statistic(summary['total_cost'])} RMB")
    print(f"Total profit: {format_statistic(summary['total_profit'])} RMB")
    print(f"Profit margin: {format_statistic(summary['profit_margin'])}%")
    print()

    # Performance by type
    print("==================================")
    print(" PERFORMANCE BY CLASS TYPE")
    print("==================================")
    print()
    for class_type, stats in by_type.items():
        print(class_type)
        print(f"Classes: {stats['classes']}")
        print(f"Attendance: {stats['attendance']}")
        print(f"Revenue: {stats['revenue']:.2f} RMB")
        print(f"Profit: {stats['profit']:.2f} RMB")
        print()

    # Most profitable class
    print("==================================")
    print(" MOST PROFITABLE CLASS")
    print("==================================")
    if top is not None:
        print(f"Class ID: {top['id']}")
        print(f"Day: {top['day']}")
        print(f"Type: {top['type']}")
        print(f"Profit: {top['profit']:.2f} RMB")
    else:
        print("No valid classes to report.")
    print("==================================")

# tests
# original dataset
valid_classes = analyze_all_classes(classes)
summary = generate_summary(valid_classes)
print(f"Revenue: {summary['total_revenue']:.2f}")   # expect 6930.00
print(f"Profit:  {summary['total_profit']:.2f}")    # expect 5480.00
# empty dataset
empty_dataset = generate_summary({}) # expect None and zero totals
print(empty_dataset)
# one valid class
one_valid_class = [{"id": 99, "day": "Tuesday", "type": "Public", "participants": 10, "price": 50, "cost": 100}]
summary = generate_summary(analyze_all_classes(one_valid_class))
print(f"std: {summary['attendance_std']}")           # expect 0
# Negative participants
class_negative_participants = {"id": 10, "day": "Monday", "type": "Public", "participants": -5, "price": 50, "cost": 100}
print(analyze_class(class_negative_participants))    # expect None
# Missing required key
class_no_required_key = {"id": 11, "day": "Sunday", "type": "Public", "participants": 10, "price": 50} # expect None
print(analyze_class(class_no_required_key ))
# Unknown class ID
print(find_class_by_id(valid_classes, 999))    # expect None
# Unknown class type
print(filter_by_type(valid_classes, "Nope"))   # expect []
# Mixed valid + invalid
mixed = [
    {"id": 1, "day": "Tuesday", "type": "Public", "participants": 10, "price": 50, "cost": 100},  # valid
    {"id": 2, "day": "Monday", "type": "Public", "participants": -1, "price": 50, "cost": 100},  # invalid
    {"id": 3, "day": "Friday", "type": "Public", "participants": 5,  "price": 50, "cost": 100},  # valid
]
print(analyze_all_classes(mixed))    # expect only ids 1 and 3
# Original record unchanged
original_record = {"id": 1, "day": "M", "type": "Public", "participants": 12, "price": 78, "cost": 250}
print("before analysis:", original_record )
analyze_class(original_record )
print("after analysis: ", original_record)    # expect identical, no "revenue" key
# Class with zero participants
zero_participants_class = {"id": 20, "day": "Saturday", "type": "Public", "participants": 0, "price": 78, "cost": 250}
print(analyze_class(zero_participants_class))  # expect Zero revenue, cost still incurred

# test
print()
print(filter_by_type(valid_classes, "Public")) #result: id 1, 2, 4
print(filter_by_type(valid_classes, "Private")) #result: []

#test
print()
print(format_statistic(None)) #result: N/A
print(format_statistic(0)) #result: 0.00
print(format_statistic(12.3456)) #result: 12:35
print_final_report([])
#result:
# Weekly performance: Valid classes: 0, Invalid records skipped: 0, Total attendance: 0, Average attendance: N/A, Median attendance: N/A, Attendance std: N/A, Highest attendance: None, Lowest attendance: None, Total revenue: 0.00 RMB, Total cost: 0.00 RMB, Total profit: 0.00 RMB, Profit margin: 0.00%
# Performaance by class type: (empty)
# Most Profitable class: No valid classes to report