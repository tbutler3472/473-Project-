
import tkinter as tk
from tkinter import ttk
from alphabeta import TicTacToe, alpha_beta_value, get_children
import time


class TicTacToeGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe AI")
        self.root.geometry("480x650")

        self.state = TicTacToe("?????????", True)
        self.buttons = []

        self.algorithm = tk.StringVar(value="Alpha-Beta")
        self.mode = tk.StringVar(value="Human vs AI")
        self.status = tk.StringVar(value="X's turn")
        self.statistics = tk.StringVar(value="No search performed")

        tk.Label(
            root,
            text="Tic-Tac-Toe AI",
            font=("Arial", 22, "bold")
        ).pack(pady=12)

        tk.Label(root, text="Search Algorithm").pack()

        ttk.Combobox(
            root,
            textvariable=self.algorithm,
            values=[
                "Minimax",
                "Alpha-Beta",
                "Ordered Alpha-Beta"
            ],
            state="readonly"
        ).pack(pady=5)

        tk.Label(root, text="Game Mode").pack()

        mode_menu = ttk.Combobox(
            root,
            textvariable=self.mode,
            values=["Human vs AI", "AI vs AI"],
            state="readonly"
        )

        mode_menu.pack(pady=5)
        mode_menu.bind(
            "<<ComboboxSelected>>",
            lambda event: self.reset()
        )

        tk.Label(
            root,
            textvariable=self.status,
            font=("Arial", 14)
        ).pack(pady=10)

        board = tk.Frame(root)
        board.pack()

        for i in range(9):
            button = tk.Button(
                board,
                text="",
                font=("Arial", 26, "bold"),
                width=5,
                height=2,
                command=lambda position=i: self.make_move(position)
            )

            button.grid(
                row=i // 3,
                column=i % 3,
                padx=2,
                pady=2
            )

            self.buttons.append(button)

        controls = tk.Frame(root)
        controls.pack(pady=12)

        tk.Button(
            controls,
            text="New Game",
            command=self.reset
        ).pack(side="left", padx=5)

        tk.Button(
            controls,
            text="AI Next Move",
            command=self.next_ai_move
        ).pack(side="left", padx=5)

        tk.Label(
            root,
            text="Search Statistics",
            font=("Arial", 14, "bold")
        ).pack(pady=5)

        tk.Label(
            root,
            textvariable=self.statistics,
            font=("Arial", 11)
        ).pack()

        self.update_board()

    def get_settings(self):
        if self.algorithm.get() == "Minimax":
            return False, False

        if self.algorithm.get() == "Ordered Alpha-Beta":
            return True, True

        return True, False

    def make_move(self, position):
        if self.state.is_end_state():
            return

        if self.mode.get() != "Human vs AI":
            return

        if not self.state.is_max_node():
            return

        if self.state.state[position] != "?":
            return

        new_state = (
            self.state.state[:position]
            + "x"
            + self.state.state[position + 1:]
        )

        self.state = TicTacToe(new_state, False)
        self.update_board()

        if not self.state.is_end_state():
            self.root.after(200, self.human_game_ai_move)

    def human_game_ai_move(self):
        if self.mode.get() == "Human vs AI":
            if not self.state.is_max_node():
                self.ai_move()

    def next_ai_move(self):
        if self.mode.get() == "AI vs AI":
            self.ai_move()

    def ai_move(self):
        if self.state.is_end_state():
            return

        pruning, ordering = self.get_settings()

        children = get_children(self.state, ordering)

        best_child = None
        best_score = -2 if self.state.is_max_node() else 2

        stats = {"calls": 0}
        start = time.perf_counter()

        for child in children:
            score = alpha_beta_value(
                child, pruning, ordering, stats
            )

            if self.state.is_max_node() and score > best_score:
                best_score = score
                best_child = child

            elif not self.state.is_max_node() and score < best_score:
                best_score = score
                best_child = child

        elapsed = time.perf_counter() - start

        self.state = best_child

        self.statistics.set(
            f"Recursive Calls: {stats['calls']:,}\n"
            f"Execution Time: {elapsed:.6f} seconds\n"
            f"Game Value: {best_score}"
        )

        self.update_board()

    def update_board(self):
        for i in range(9):
            symbol = self.state.state[i]

            if symbol == "?":
                self.buttons[i].config(text="")
            elif symbol == "x":
                self.buttons[i].config(text="X", fg="blue")
            else:
                self.buttons[i].config(text="O", fg="red")

        if self.state.is_end_state():
            if self.state.value() == 1:
                self.status.set("X wins!")
            elif self.state.value() == -1:
                self.status.set("O wins!")
            else:
                self.status.set("Draw!")

        elif self.state.is_max_node():
            self.status.set("X's turn")
        else:
            self.status.set("O's turn")

    def reset(self):
        self.state = TicTacToe("?????????", True)
        self.statistics.set("No search performed")
        self.update_board()


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()
