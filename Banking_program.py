import tkinter as tk
from tkinter import messagebox

class BankingSystem:
    def __init__(self, master):
        self.master = master
        self.master.title("Banking System")
        
        # Initialize account balance
        self.balance = 0.0
        
        self.create_widgets()

    def create_widgets(self):
        # Balance Display
        self.balance_label = tk.Label(self.master, text=f"Current Balance: ${self.balance:.2f}", font=("Arial", 16))
        self.balance_label.pack(pady=20)

        # Amount Entry
        self.amount_label = tk.Label(self.master, text="Enter Amount:", font=("Arial", 14))
        self.amount_label.pack(pady=5)
        
        self.amount_entry = tk.Entry(self.master, font=("Arial", 14))
        self.amount_entry.pack(pady=10)

        # Transaction Buttons
        self.deposit_button = tk.Button(self.master, text="Deposit", command=self.deposit, font=("Arial", 14))
        self.deposit_button.pack(pady=5)

        self.withdraw_button = tk.Button(self.master, text="Withdraw", command=self.withdraw, font=("Arial", 14))
        self.withdraw_button.pack(pady=5)

        # Transaction History
        self.history_label = tk.Label(self.master, text="Transaction History:", font=("Arial", 14))
        self.history_label.pack(pady=5)

        self.history_text = tk.Text(self.master, height=10, width=40, font=("Arial", 12))
        self.history_text.pack(pady=10)

    def update_balance_display(self):
        self.balance_label.config(text=f"Current Balance: ${self.balance:.2f}")

    def deposit(self):
        try:
            amount = float(self.amount_entry.get())
            if amount <= 0:
                messagebox.showerror("Error", "Please enter a positive amount")
                return
            
            self.balance += amount
            self.update_balance_display()
            self.add_to_history(f"Deposit: +${amount:.2f}")
            self.amount_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    def withdraw(self):
        try:
            amount = float(self.amount_entry.get())
            if amount <= 0:
                messagebox.showerror("Error", "Please enter a positive amount")
                return
            
            if amount > self.balance:
                messagebox.showerror("Error", "Insufficient funds")
                return
            
            self.balance -= amount
            self.update_balance_display()
            self.add_to_history(f"Withdrawal: -${amount:.2f}")
            self.amount_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    def add_to_history(self, transaction):
        self.history_text.insert(tk.END, f"{transaction}\nBalance: ${self.balance:.2f}\n\n")
        self.history_text.see(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = BankingSystem(root)
    root.mainloop()