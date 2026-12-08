print("Welcome to Zumba Revenue Calculator!")
participants = int(input("Number of participants: "))
price = int(input("Price per participant: "))
revenue = participants * price
venue_cost = int(input("Venue expenses: "))
remaining = revenue - venue_cost
print("---------- REPORT ----------")
print(f"Participants: {participants}")
print(f"Revenue: ¥{revenue}")
print(f"Expenses: ¥{venue_cost}")
print(f"Remaining: ¥{remaining}")
print("----------------------------")