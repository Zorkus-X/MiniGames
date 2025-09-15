# Rock Paper and Scissors Game
# The user plays against the computer
import random

choices = ["rock", "paper", "scissors"]
playing = True

print("Welcome to Rock, Paper, Scissors!")

while playing:
    user_input = input("Enter 'rock', 'paper', or 'scissors' to play or 'q' to quit: ").strip().lower()
    
    if user_input in choices:
        computer_choice = random.choice(choices)
        print(f"You chose: {user_input}")
        print(f"Computer chose: {computer_choice}")
        
        if user_input == computer_choice:
            print("It's a tie!")
        elif (user_input == "rock" and computer_choice == "scissors") or \
             (user_input == "paper" and computer_choice == "rock") or \
             (user_input == "scissors" and computer_choice == "paper"):
            print("You win!")
        else:
            print("You lose!")
    elif user_input == "q":
        playing = False
        print("Thanks for playing!")
    else:
        print("Invalid input. Please try again.")
            # Rock Papers and Scissors Game)
            # The user plays agaisnt the computer)