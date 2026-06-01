
import tkinter as tk
from tkinter import messagebox
from models import GuessTheNumberGame


class GameGUI:

    def __init__(self, root):

        self.game = GuessTheNumberGame()

        self.root = root
        self.root.title("Guess The Number")
        self.root.geometry("450x350")
        self.root.configure(bg="#1e1e1e")

        self.title_label = tk.Label(
            root,
            text="🎮 Guess The Number",
            font=("Arial", 20, "bold"),
            fg="cyan",
            bg="#1e1e1e"
        )
        self.title_label.pack(pady=10)

        self.info_label = tk.Label(
            root,
            text="Choose Difficulty",
            font=("Arial", 12),
            fg="white",
            bg="#1e1e1e"
        )
        self.info_label.pack()

        self.difficulty_var = tk.StringVar(value="Easy")

        self.easy_btn = tk.Radiobutton(
            root,
            text="Easy (1-10)",
            variable=self.difficulty_var,
            value="Easy",
            fg="lightgreen",
            bg="#1e1e1e",
            selectcolor="#333333"
        )
        self.easy_btn.pack()

        self.medium_btn = tk.Radiobutton(
            root,
            text="Medium (1-50)",
            variable=self.difficulty_var,
            value="Medium",
            fg="orange",
            bg="#1e1e1e",
            selectcolor="#333333"
        )
        self.medium_btn.pack()

        self.hard_btn = tk.Radiobutton(
            root,
            text="Hard (1-100)",
            variable=self.difficulty_var,
            value="Hard",
            fg="red",
            bg="#1e1e1e",
            selectcolor="#333333"
        )
        self.hard_btn.pack()

        self.start_btn = tk.Button(
            root,
            text="Start Game",
            command=self.start_game,
            bg="cyan",
            fg="black",
            font=("Arial", 11, "bold")
        )
        self.start_btn.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=10)

        self.guess_btn = tk.Button(
            root,
            text="Guess",
            command=self.make_guess,
            bg="lime",
            fg="black",
            font=("Arial", 11, "bold")
        )
        self.guess_btn.pack()

        self.result_label = tk.Label(
            root,
            text="",
            font=("Arial", 14, "bold"),
            fg="yellow",
            bg="#1e1e1e"
        )
        self.result_label.pack(pady=15)

        self.score_label = tk.Label(
            root,
            text=f"🏆 High Score: {self.game.high_score}",
            font=("Arial", 12),
            fg="gold",
            bg="#1e1e1e"
        )
        self.score_label.pack()

    def start_game(self):

        difficulty = self.difficulty_var.get()
        self.game.choose_difficulty(difficulty)

        self.result_label.config(
            text=f"Game Started! Guess between 1 and {self.game.max_number}"
        )

    def make_guess(self):

        try:
            guess = int(self.entry.get())

            result = self.game.check_guess(guess)

            if result in ["Too low!", "low"]:
                self.result_label.config(text=result, fg="orange")
            elif result in ["Too high!", "high"]:
                self.result_label.config(text=result, fg="red")

            else:
                self.result_label.config(
                    text=f"🎉 Correct! Attempts: {self.game.attempts}",
                    fg="lightgreen"
                )

                self.score_label.config(
                    text=f"🏆 High Score: {self.game.high_score}"
                )

                messagebox.showinfo(
                    "Winner",
                    f"You guessed the number in {self.game.attempts} attempts!"
                )

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")


root = tk.Tk()
app = GameGUI(root)
root.mainloop()
