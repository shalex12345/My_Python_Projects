print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

contribution = tip / 100 * bill + bill
print(f"Bill with tip: ${round(contribution, 2)}")
Bill_per_person = round(contribution, 2) / people
print(f"Bill per person: {Bill_per_person}")
