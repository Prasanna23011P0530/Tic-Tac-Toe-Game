# Tic Tac Toe Game

board = [' ' for x in range(9)]

# Function to print board
def print_board():
    print("\n")
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--|---|--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--|---|--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

# Function to check winner
def check_winner(player):
    
    winning_positions = [
        [0,1,2], [3,4,5], [6,7,8],   # Rows
        [0,3,6], [1,4,7], [2,5,8],   # Columns
        [0,4,8], [2,4,6]             # Diagonals
    ]

    for position in winning_positions:
        if board[position[0]] == board[position[1]] == board[position[2]] == player:
            return True

    return False

# Function to check draw
def check_draw():
    return ' ' not in board

# Main Game
current_player = "X"

while True:

    print_board()

    try:
        move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1

        if move < 0 or move > 8:
            print("Invalid position!")
            continue

        if board[move] != ' ':
            print("Position already taken!")
            continue

        board[move] = current_player

        # Check winner
        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            break

        # Check draw
        if check_draw():
            print_board()
            print("Match Draw!")
            break

        # Switch player
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    except ValueError:
        print("Please enter a valid number!")