import random
from rock_paper_scissors_ascii import ROCK, PAPER, SCISSORS

print("Type 0 for Rock, 1 for Paper or 2 for Scissors\n")

user_choice = int(input("Your choice: "))

computer_choice = random.randint(0, 2)

if user_choice == 0:
    print(ROCK)
elif user_choice == 1:
    print(PAPER)
elif user_choice == 2:
    print(SCISSORS)
else:
    print("You typed an invalid number, you lose!")
    exit()

print("Computer chose:")
if computer_choice == 0:
    print(ROCK)
elif computer_choice == 1:
    print(PAPER)
elif computer_choice == 2:
    print(SCISSORS)

if user_choice == computer_choice:
    print("It's a draw")
elif (user_choice == 0 and computer_choice == 2) or (user_choice == 1 and computer_choice == 0) or (user_choice == 2 and computer_choice == 1):
    print("You win!")
else:
    print("You lose!")