import random

# random_integer = random.randint(1, 10)
# print(random_integer)

# Generates a random float between 0 and 1:
# print(random.random())
# # OR
# print(random.random() * 10)

# random_float = random.uniform(1,10)
# print(random_float)

# def Tossing():
#     Toss_opt = ['Heads', 'Tails']
#     Toss = random.choice(Toss_opt)
#     print(Toss)
#
#
# def flip():
#     f = input("Flip the coin : Say Flip(F)")
#     if f == "F" or f == "f":
#         Tossing()
#
# flip()

# random_H_or_T = random.randint(0, 1)
#
# if random_H_or_T == 0:
#     print("HEADS")
# else:
#     print("TAILS")

random_choice = random.random()
if random_choice >= 0.0 and random_choice <= 0.5:
    print("Heads")
    print(random_choice)
else:
    print("Tails")
    print(random_choice)