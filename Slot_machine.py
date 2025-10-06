import tkinter as tk
from tkinter import messagebox
import random

class SlotMachine:
    def __init__(self, master):
        self.master = master
        self.master.title("Slot Machine")
        
        self.credits = 100
        self.symbols = ["🍎", "🍋", "🍒", "💎", "🌟"]
        self.bet = 10
        
        self.create_widgets()

    def create_widgets(self):
        # Credits display
        self.credits_label = tk.Label(self.master, text=f"Credits: ${self.credits}", font=("Arial", 16))
        self.credits_label.pack(pady=10)

        # Slots display
        self.slots_frame = tk.Frame(self.master)
        self.slots_frame.pack(pady=20)

        self.slot_labels = []
        for i in range(3):
            label = tk.Label(self.slots_frame, text="?", font=("Arial", 48))
            label.pack(side=tk.LEFT, padx=10)
            self.slot_labels.append(label)

        # Spin button
        self.spin_button = tk.Button(self.master, text=f"Spin (${self.bet})", command=self.spin, font=("Arial", 14))
        self.spin_button.pack(pady=10)

        # Result label
        self.result_label = tk.Label(self.master, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)

    def spin(self):
        if self.credits < self.bet:
            messagebox.showerror("Error", "Not enough credits!")
            return

        self.credits -= self.bet
        self.credits_label.config(text=f"Credits: ${self.credits}")

        # Generate random symbols
        result = [random.choice(self.symbols) for _ in range(3)]
        
        # Update display
        for i, symbol in enumerate(result):
            self.slot_labels[i].config(text=symbol)

        # Check for wins
        if all(symbol == result[0] for symbol in result):
            winnings = self.bet * 10
            self.credits += winnings
            self.result_label.config(text=f"Jackpot! Won ${winnings}!", fg="green")
        elif result.count(result[0]) == 2 or result.count(result[1]) == 2:
            winnings = self.bet * 2
            self.credits += winnings
            self.result_label.config(text=f"Two of a kind! Won ${winnings}!", fg="blue")
        else:
            self.result_label.config(text="Try again!", fg="red")

        self.credits_label.config(text=f"Credits: ${self.credits}")

        # Check if game over
        if self.credits < self.bet:
            messagebox.showinfo("Game Over", "Out of credits!")
            self.master.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = SlotMachine(root)
    root.mainloop()