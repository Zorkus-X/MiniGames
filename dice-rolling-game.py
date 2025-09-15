import random

playing = True
while playing:
    user_input = input("Press 'r' to roll the dice or 'q' to quit: ").strip().lower()
    
    if user_input == 'r':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        print(f"You rolled a {die1} and a {die2}. Total: {total}")
    elif user_input == 'q':
        playing = False
        print("Thanks for playing!")
    else:
        print("Invalid input. Please try again.")
        # Dice rolling game
        # The user can roll two dice and see the result
        continue
    
