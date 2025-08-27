import random
from turtledemo.nim import computerzug

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors."))
# #
# # if user_choice == 0:
# #     user_choice = "Rock"
# #     print(f"Your choice : Rock {rock}")
# # elif user_choice == 1:
# #     user_choice = "Paper"
# #     print(f"Your choice : Paper {paper}")
# # elif user_choice == 2:
# #     user_choice = "Scissors"
# #     print(f"Your choice : Scissors {scissors}")
# # else:
# #     print("Invalid Inout")
# #
# # choices = ["Rock", "Paper", "Scissors"]
# #
# # computer_choice = random.choice(choices)
# #
# # if computer_choice == "Rock":
# #     print(f"Computer's choice : Rock {rock}")
# # elif computer_choice == "Paper":
# #     print(f"Computer's choice : Paper {paper}")
# # else:
# #     print(f"Computer's choice :Scissors {scissors}")
# #
# # if computer_choice == user_choice:
# #     print("Draw")
# # elif user_choice == "Rock" and computer_choice == "Paper":
# #     print("Computer wins")
# # elif user_choice == "Rock" and computer_choice == "Scissors":
# #     print("You win")
# # elif user_choice == "Paper" and computer_choice == "Rock":
# #     print("You win")
# # elif user_choice == 'Paper' and computer_choice == "Scissors":
# #     print("Computer wins")
# # elif user_choice == "Scissors" and computer_choice == "Paper":
# #     print("You win")
# # else:
# #     print("Computer Wins")

choices = [rock, paper, scissors]
user_choice = int(input("Enter your choice : 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

if 0 <= user_choice <= 2:
    print(f"Your Choice : {user_choice} {choices[user_choice]}")

computer_choice = random.randint(0, 2)
print(f"Computer's Choice : {computer_choice}")
print(choices[computer_choice])

if user_choice == 0 and computer_choice == 2:
    print("You win!")
elif computer_choice == 0 and user_choice == 0:
    print("You loose!")
elif user_choice < computer_choice:
    print("You lost!")
elif user_choice > computer_choice:
    print("You lost!")
elif user_choice == computer_choice:
    print("It's a draw!")
elif user_choice >= 3 or user_choice < 0:
    print("Invalid Input, YOU LOOSE!")
