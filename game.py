import random
choices=["rock","paper","scissors"]
user_score=0
computer_score=0
print("welcome to rock, paper seissors game")
while True:
    print("\nchoose: rock,paper,or scissors")
    user_choice = input("your choice:").lower()
    if user_choice not in choices:
        print("Invalid choice please select rock,paper,scissors.")
        continue
    computer_choice=random.choice(choices)
    print(f"\n you chose:{user_choice}")
    print(f"\n computer chose:{computer_choice}")
    if user_choice == computer_choice:
        print("It's a tie")
    elif(
        (user_choice == "rock" and computer_choice == "scissors") or \
     (user_choice == "scissors" and computer_choice == "paper") or \
     (user_choice == "peper" and computer_choice == "rock")
     ):
        print("you win this round")
        user_score +=1
    else:
        print("computer win this round")
        computer_score +=1
    print(f"\n score -> you:{user_score},computer:{computer_score}")
    play_again=input("\ndo you want to play again(yes/no)").lower()
    if play_again !="yes":
        print("\n game over")
        print(f"final score-> you:{user_score},computer:{computer_score}")
        print("thanks for playing!")
        break