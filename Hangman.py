import tkinter as tk
from tkinter import messagebox
import random

class HangmanGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Hangman")
        
        self.words = ["PYTHON", "PROGRAMMING", "COMPUTER", "ALGORITHM", "DATABASE", "NETWORK"]
        self.max_tries = 6
        self.init_game()
        self.create_widgets()

    def init_game(self):
        self.word = random.choice(self.words)
        self.guessed_letters = set()
        self.remaining_tries = self.max_tries
        self.current_state = ["_" for _ in self.word]

    def create_widgets(self):
        # Word display
        self.word_label = tk.Label(self.master, text=" ".join(self.current_state), font=("Arial", 24))
        self.word_label.pack(pady=20)

        # Tries remaining
        self.tries_label = tk.Label(self.master, text=f"Tries remaining: {self.remaining_tries}", font=("Arial", 16))
        self.tries_label.pack(pady=10)

        # Letter entry
        self.letter_var = tk.StringVar()
        self.letter_entry = tk.Entry(self.master, textvariable=self.letter_var, font=("Arial", 14), width=5)
        self.letter_entry.pack(pady=10)

        # Guess button
        self.guess_button = tk.Button(self.master, text="Guess", command=self.make_guess, font=("Arial", 14))
        self.guess_button.pack(pady=10)

        # Guessed letters display
        self.guessed_label = tk.Label(self.master, text="Guessed letters: ", font=("Arial", 14))
        self.guessed_label.pack(pady=10)

        # New game button
        self.new_game_button = tk.Button(self.master, text="New Game", command=self.new_game, font=("Arial", 14))
        self.new_game_button.pack(pady=10)

    def make_guess(self):
        letter = self.letter_var.get().upper()
        self.letter_var.set("")  # Clear entry

        if not letter.isalpha() or len(letter) != 1:
            messagebox.showwarning("Invalid Input", "Please enter a single letter.")
            return

        if letter in self.guessed_letters:
            messagebox.showinfo("Repeat", "You already guessed that letter!")
            return

        self.guessed_letters.add(letter)
        self.guessed_label.config(text="Guessed letters: " + " ".join(sorted(self.guessed_letters)))

        if letter in self.word:
            for i, char in enumerate(self.word):
                if char == letter:
                    self.current_state[i] = letter
            self.word_label.config(text=" ".join(self.current_state))

            if "_" not in self.current_state:
                messagebox.showinfo("Congratulations!", "You won!")
                self.new_game()
        else:
            self.remaining_tries -= 1
            self.tries_label.config(text=f"Tries remaining: {self.remaining_tries}")

            if self.remaining_tries == 0:
                messagebox.showinfo("Game Over", f"The word was: {self.word}")
                self.new_game()

    def new_game(self):
        self.init_game()
        self.word_label.config(text=" ".join(self.current_state))
        self.tries_label.config(text=f"Tries remaining: {self.remaining_tries}")
        self.guessed_letters = set()
        self.guessed_label.config(text="Guessed letters: ")

if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanGame(root)
    root.mainloop()