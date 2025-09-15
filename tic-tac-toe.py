#Tic Tac Toe Game
#The user plays agaisnt the computer
#Whoever wins gets some cake
import random

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)
    print("\n")

def check_winner(board, player):
    # Rows
    for row in board:
        if all(s == player for s in row):
            return True
    # Columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    # Diagonals
    if all(board[i][i] == player for i in range(3)) or \
       all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def is_board_full(board):
    return all(cell != " " for row in board for cell in row)

def get_computer_move(board):
    empty_cells = [(row, col) for row in range(3) for col in range(3) if board[row][col] == " "]
    return random.choice(empty_cells) if empty_cells else None

# Game loop
board = [[" " for _ in range(3)] for _ in range(3)]
current_player = "X"
playing = True

print("Welcome to Tic Tac Toe!")
print_board(board)

while playing:
    if current_player == "X":  # Human turn
        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter col (0-2): "))
        except ValueError:
            print("Invalid input. Please enter numbers 0-2.")
            continue
    else:  # Computer turn
        move = get_computer_move(board)
        if move:
            row, col = move
            print(f"Computer chooses: {row}, {col}")
        else:
            print("It's a tie!")
            break

    if row not in range(3) or col not in range(3):
        print("Invalid position. Try again.")
        continue
    if board[row][col] != " ":
        print("That spot is taken. Try again.")
        continue

    board[row][col] = current_player
    print_board(board)

    if check_winner(board, current_player):
        print(f"🎉 Player {current_player} wins!")
        break
    if is_board_full(board):
        print("It's a tie!")
        break

    # Switch players
    current_player = "O" if current_player == "X" else "X"

            


              