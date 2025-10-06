import tkinter as tk
from tkinter import messagebox

class CreditCardVerifier:
    def __init__(self, master):
        self.master = master
        self.master.title("Credit Card Verifier")
        
        self.create_widgets()

    def create_widgets(self):
        # Create and pack the card number entry
        self.card_label = tk.Label(self.master, text="Enter Credit Card Number:", font=("Arial", 14))
        self.card_label.pack(pady=10)

        self.card_entry = tk.Entry(self.master, font=("Arial", 14))
        self.card_entry.pack(pady=10)

        # Create and pack the verify button
        self.verify_button = tk.Button(self.master, text="Verify", command=self.verify_card, font=("Arial", 14))
        self.verify_button.pack(pady=10)

        # Create and pack the result label
        self.result_label = tk.Label(self.master, text="", font=("Arial", 14))
        self.result_label.pack(pady=20)

    def verify_card(self):
        card_number = self.card_entry.get().replace(" ", "")
        
        if not card_number.isdigit():
            messagebox.showerror("Error", "Please enter only numbers")
            return

        if self.luhn_algorithm(card_number):
            card_type = self.get_card_type(card_number)
            self.result_label.config(text=f"Valid {card_type} card number", fg="green")
        else:
            self.result_label.config(text="Invalid card number", fg="red")

    def luhn_algorithm(self, card_number):
        # Convert string to list of integers
        digits = [int(d) for d in card_number]
        
        # Double every second digit from right to left
        for i in range(len(digits) - 2, -1, -2):
            digits[i] *= 2
            if digits[i] > 9:
                digits[i] -= 9
        
        # Sum all digits
        total = sum(digits)
        
        # Valid if sum is divisible by 10
        return total % 10 == 0

    def get_card_type(self, card_number):
        # Common credit card patterns
        if card_number.startswith('4'):
            return 'Visa'
        elif card_number.startswith(('51','52','53','54','55')):
            return 'MasterCard'
        elif card_number.startswith(('34','37')):
            return 'American Express'
        elif card_number.startswith('6'):
            return 'Discover'
        else:
            return 'Unknown'

if __name__ == "__main__":
    root = tk.Tk()
    app = CreditCardVerifier(root)
    root.mainloop()