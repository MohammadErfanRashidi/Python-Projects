import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessingGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Number Guessing Game")
        
        self.target_number = random.randint(1, 100)
        self.attempts = 0

        self.create_widgets()

    def create_widgets(self):
        self.instruction_label = tk.Label(self.master, text="Guess a number between 1 and 100", font=("Arial", 16))
        self.instruction_label.pack(pady=20)

        self.guess_entry = tk.Entry(self.master)
        self.guess_entry.pack(pady=10)

        self.submit_button = tk.Button(self.master, text="Submit Guess", command=self.check_guess)
        self.submit_button.pack(pady=10)

        self.result_label = tk.Label(self.master, text="", font=("Arial", 14))
        self.result_label.pack(pady=20)

    def check_guess(self):
        try:
            guess = int(self.guess_entry.get())
            self.attempts += 1
            
            if guess < 1 or guess > 100:
                self.result_label.config(text="Please guess a number between 1 and 100.")
            elif guess < self.target_number:
                self.result_label.config(text="Too low! Try again.")
            elif guess > self.target_number:
                self.result_label.config(text="Too high! Try again.")
            else:
                messagebox.showinfo("Congratulations!", f"You guessed the number {self.target_number} in {self.attempts} attempts!")
                self.master.quit()
        except ValueError:
            self.result_label.config(text="Please enter a valid number.")

if __name__ == "__main__":
    root = tk.Tk()
    app = NumberGuessingGame(root)
    root.mainloop()