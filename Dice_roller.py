import tkinter as tk
import random

class DiceRoller:
    def __init__(self, master):
        self.master = master
        self.master.title("Dice Roller")
        
        self.create_widgets()

    def create_widgets(self):
        self.roll_button = tk.Button(self.master, text="Roll Dice", command=self.roll_dice, font=("Arial", 16))
        self.roll_button.pack(pady=20)

        self.result_label = tk.Label(self.master, text="", font=("Arial", 24))
        self.result_label.pack(pady=20)

        self.dice_matrix_label = tk.Label(self.master, text="", font=("Courier", 24), justify="center")
        self.dice_matrix_label.pack(pady=20)

    def roll_dice(self):
        dice_result = random.randint(1, 6)
        self.result_label.config(text=f"You rolled: {dice_result}")
        self.display_dice_matrix(dice_result)

    def display_dice_matrix(self, number):
        dice_shapes = {
            1: "   \n O \n   ",
            2: "O  \n   \n  O",
            3: "O  \n O \n  O",
            4: "O O\n   \nO O",
            5: "O O\n O \nO O",
            6: "O O\nO O\nO O"
        }
        self.dice_matrix_label.config(text=dice_shapes[number])

if __name__ == "__main__":
    root = tk.Tk()
    app = DiceRoller(root)
    root.mainloop()