import tkinter as tk
from tkinter import messagebox
import random

class RockPaperScissors:
    def __init__(self, master):
        self.master = master
        self.master.title("Rock Paper Scissors Game")
        
        self.target_score = 3 
        self.user_score = 0
        self.computer_score = 0

        self.create_widgets()

    def create_widgets(self):
        self.instruction_label = tk.Label(self.master, text="Choose Rock, Paper, or Scissors", font=("Arial", 16))
        self.instruction_label.pack(pady=20)

        self.rock_button = tk.Button(self.master, text="Rock", command=lambda: self.play("Rock"))
        self.rock_button.pack(side=tk.LEFT, padx=10)

        self.paper_button = tk.Button(self.master, text="Paper", command=lambda: self.play("Paper"))
        self.paper_button.pack(side=tk.LEFT, padx=10)

        self.scissors_button = tk.Button(self.master, text="Scissors", command=lambda: self.play("Scissors"))
        self.scissors_button.pack(side=tk.LEFT, padx=10)

        self.result_label = tk.Label(self.master, text="", font=("Arial", 14))
        self.result_label.pack(pady=20)

        self.score_label = tk.Label(self.master, text=f"Score - You: {self.user_score} | Computer: {self.computer_score}", font=("Arial", 14))
        self.score_label.pack(pady=20)

    def play(self, user_choice):
        computer_choice = random.choice(["Rock", "Paper", "Scissors"])
        result = self.determine_winner(user_choice, computer_choice)

        if result == "User":
            self.user_score += 1
            self.result_label.config(text=f"You chose {user_choice}. Computer chose {computer_choice}. You win this round!")
        elif result == "Computer":
            self.computer_score += 1
            self.result_label.config(text=f"You chose {user_choice}. Computer chose {computer_choice}. You lose this round.")
        else:
            self.result_label.config(text=f"You chose {user_choice}. Computer chose {computer_choice}. It's a tie!")

        self.score_label.config(text=f"Score - You: {self.user_score} | Computer: {self.computer_score}")

        if self.user_score >= self.target_score:
            self.end_game("You win the game!")
        elif self.computer_score >= self.target_score:
            self.end_game("You lose the game!")

    def determine_winner(self, user, computer):
        if user == computer:
            return "Tie"
        elif (user == "Rock" and computer == "Scissors") or (user == "Paper" and computer == "Rock") or (user == "Scissors" and computer == "Paper"):
            return "User"
        else:
            return "Computer"

    def end_game(self, message):
        messagebox.showinfo("Game Over", f"{message}\nFinal Score - You: {self.user_score} | Computer: {self.computer_score}")
        self.master.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissors(root)
    root.mainloop()
