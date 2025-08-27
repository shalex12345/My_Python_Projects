import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

choice = random.randint(1, 5)
print(choice)
# print(f"{random.choice(friends)} is going to pay the bill.")
if choice == 1:
    print("Alice is going to pay the bill.")
elif choice == 2:
    print("Bob is going to pay the bill.")
elif choice == 3:
    print("Charlie is going to pay the bill.")
elif choice == 4:
    print("David is going to pay the bill.")
else:
    print("Emanuel is going to pay the bill.")
