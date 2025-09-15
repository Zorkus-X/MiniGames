# Generate a random number
# The user has to guess the number
import random
number_to_guess = random.randint(1, 100)
playing = True
print("Welcome to the number guessing game!")
print("I have selected a number between 1 and 100.")

while playing:
    user_input = input("Guess a number between 1 and 100 or type 'q' to quit: ").strip().lower()
    
    if user_input == "q":
        playing = False
        print("Thanks for playing!")
    else:
        try:
            guess = int(user_input)
            if guess <1 or guess > 100:
                print("Please guess a number within the range of 1 to 100.")
            elif guess < number_to_guess:
                print("Too low! Try again,")
            elif guess > number_to_guess:
                print("Too high! Try again,")
            else:
                print("Congratulations! You've guessed the number!")
                playing = False
        except ValueError:
            print("Invalid input. Please enter a number or 'q' to quit.")
        # Number guessing game
        # The user has to guess the number
