import tkinter as tk
from tkinter import messagebox
import random

# ---------------------------
# Tic Tac Toe Game (GUI)
# ---------------------------

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Tic Tac Toe")
        self.root.configure(bg="#20232a")
        self.current_player = "X"
        self.vs_computer = False
        self.board = [" " for _ in range(9)]
        self.create_ui()

    def create_ui(self):
        """Create the main interface."""
        title = tk.Label(
            self.root, text="Tic Tac Toe", font=("Poppins", 24, "bold"),
            bg="#20232a", fg="#61dafb"
        )
        title.grid(row=0, column=0, columnspan=3, pady=10)

        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                self.root, text=" ", font=("Arial", 20, "bold"),
                bg="#282c34", fg="white", width=5, height=2,
                command=lambda i=i: self.make_move(i)
            )
            btn.grid(row=(i // 3) + 1, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)

        self.status_label = tk.Label(
            self.root, text=f"Player {self.current_player}'s turn",
            font=("Poppins", 14), bg="#20232a", fg="#61dafb"
        )
        self.status_label.grid(row=4, column=0, columnspan=3, pady=10)

        tk.Button(
            self.root, text="Restart", command=self.reset_board,
            bg="#61dafb", fg="#20232a", font=("Poppins", 12, "bold"),
            width=10
        ).grid(row=5, column=0, columnspan=1, pady=10)

        tk.Button(
            self.root, text="Play vs Computer", command=self.toggle_mode,
            bg="#61dafb", fg="#20232a", font=("Poppins", 12, "bold"),
            width=15
        ).grid(row=5, column=1, columnspan=2, pady=10)

    def make_move(self, index):
        """Handle a player's move."""
        if self.board[index] == " ":
            self.board[index] = self.current_player
            self.buttons[index].config(text=self.current_player)
            if self.check_winner(self.current_player):
                messagebox.showinfo("Game Over", f"🏆 Player {self.current_player} wins!")
                self.reset_board()
                return
            elif " " not in self.board:
                messagebox.showinfo("Game Over", "🤝 It's a tie!")
                self.reset_board()
                return
            self.switch_player()

            # AI Move (if enabled)
            if self.vs_computer and self.current_player == "O":
                self.root.after(500, self.ai_move)

    def switch_player(self):
        """Switch turns."""
        self.current_player = "O" if self.current_player == "X" else "X"
        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self, mark):
        """Check all winning combinations."""
        wins = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        return any(all(self.board[i] == mark for i in combo) for combo in wins)

    def ai_move(self):
        """Simple AI move logic."""
        available = [i for i, v in enumerate(self.board) if v == " "]
        if not available:
            return

        # Try to win or block
        for mark in ["O", "X"]:
            for move in available:
                copy = self.board[:]
                copy[move] = mark
                if self.check_winner(mark):
                    index = move if mark == "O" else move
                    self.board[index] = "O"
                    self.buttons[index].config(text="O")
                    if self.check_winner("O"):
                        messagebox.showinfo("Game Over", "🤖 Computer wins!")
                        self.reset_board()
                    else:
                        self.switch_player()
                    return

        # Otherwise pick random
        move = random.choice(available)
        self.board[move] = "O"
        self.buttons[move].config(text="O")

        if self.check_winner("O"):
            messagebox.showinfo("Game Over", "🤖 Computer wins!")
            self.reset_board()
        elif " " not in self.board:
            messagebox.showinfo("Game Over", "🤝 It's a tie!")
            self.reset_board()
        else:
            self.switch_player()

    def reset_board(self):
        """Reset the game board."""
        self.board = [" " for _ in range(9)]
        for btn in self.buttons:
            btn.config(text=" ", state=tk.NORMAL)
        self.current_player = "X"
        self.status_label.config(text="Player X's turn")

    def toggle_mode(self):
        """Toggle between PvP and PvC."""
        self.vs_computer = not self.vs_computer
        mode = "Computer" if self.vs_computer else "Player"
        messagebox.showinfo("Mode Changed", f"Now playing vs {mode}")
        self.reset_board()


# ---------------------------
# Run the Game
# ---------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
