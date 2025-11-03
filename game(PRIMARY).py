# 🎮 Advanced Tic Tac Toe: Player vs Player or Player vs Computer
import random
from colorama import Fore, Style, init

init(autoreset=True)

def display_board(board):
    """Display the current board with colors."""
    colored_board = []
    for cell in board:
        if cell == "X":
            colored_board.append(Fore.CYAN + "X" + Style.RESET_ALL)
        elif cell == "O":
            colored_board.append(Fore.MAGENTA + "O" + Style.RESET_ALL)
        else:
            colored_board.append(cell)

    print("\n")
    print(f" {colored_board[0]} | {colored_board[1]} | {colored_board[2]} ")
    print("---|---|---")
    print(f" {colored_board[3]} | {colored_board[4]} | {colored_board[5]} ")
    print("---|---|---")
    print(f" {colored_board[6]} | {colored_board[7]} | {colored_board[8]} ")
    print("\n")


def check_winner(board, mark):
    """Check if the given mark has won."""
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    return any(all(board[i] == mark for i in combo) for combo in win_combinations)


def is_full(board):
    """Check if the board is full."""
    return all(space in ["X", "O"] for space in board)


def get_available_moves(board):
    """Return list of available positions."""
    return [i for i, space in enumerate(board) if space == " "]


def ai_move(board):
    """Simple AI logic: try to win, block, or pick random."""
    for move in get_available_moves(board):
        board_copy = board[:]
        board_copy[move] = "O"
        if check_winner(board_copy, "O"):
            return move

    for move in get_available_moves(board):
        board_copy = board[:]
        board_copy[move] = "X"
        if check_winner(board_copy, "X"):
            return move

    if 4 in get_available_moves(board):  # take center
        return 4

    corners = [i for i in [0, 2, 6, 8] if i in get_available_moves(board)]
    if corners:
        return random.choice(corners)

    return random.choice(get_available_moves(board))


def play_game(mode="PVP"):
    """Main game loop."""
    board = [" "] * 9
    current_player = "X"

    print(Fore.YELLOW + "\n🎮 Welcome to Tic Tac Toe!\n" + Style.RESET_ALL)
    display_board([str(i+1) for i in range(9)])  # show guide
    print("\n")

    while True:
        display_board(board)

        if mode == "PVC" and current_player == "O":
            move = ai_move(board)
            print(Fore.MAGENTA + f"Computer chooses position {move + 1}" + Style.RESET_ALL)
        else:
            try:
                move = int(input(Fore.CYAN + f"Player {current_player}, choose position (1-9): " + Style.RESET_ALL)) - 1
                if board[move] != " ":
                    print(Fore.RED + "❌ That spot is already taken. Try again." + Style.RESET_ALL)
                    continue
            except (ValueError, IndexError):
                print(Fore.RED + "⚠️ Invalid input. Choose a number 1–9." + Style.RESET_ALL)
                continue

        board[move] = current_player

        # Check for win or tie
        if check_winner(board, current_player):
            display_board(board)
            print(Fore.GREEN + f"🏆 Player {current_player} wins!" + Style.RESET_ALL)
            break
        elif is_full(board):
            display_board(board)
            print(Fore.YELLOW + "🤝 It's a tie!" + Style.RESET_ALL)
            break

        # Switch turn
        current_player = "O" if current_player == "X" else "X"

    play_again = input("Play again? (y/n): ").lower()
    if play_again == "y":
        start_game()
    else:
        print(Fore.BLUE + "👋 Thanks for playing Tic Tac Toe!" + Style.RESET_ALL)


def start_game():
    """Choose game mode."""
    print(Fore.YELLOW + "Choose game mode:" + Style.RESET_ALL)
    print("1️⃣  Player vs Player")
    print("2️⃣  Player vs Computer")
    choice = input("Enter 1 or 2: ")

    if choice == "1":
        play_game("PVP")
    elif choice == "2":
        play_game("PVC")
    else:
        print(Fore.RED + "Invalid choice! Try again." + Style.RESET_ALL)
        start_game()


# Run game
if __name__ == "__main__":
    start_game()
