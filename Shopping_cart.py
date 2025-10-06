import tkinter as tk
from tkinter import messagebox

class CoffeeShop:
    def __init__(self, master):
        self.master = master
        self.master.title("Coffee Shop")
        
        self.menu = {
            'Espresso': 2.50,
            'Latte': 3.00,
            'Cappuccino': 3.50,
            'Mocha': 4.00,
            'Americano': 2.00
        }
        self.order = []

        self.create_widgets()

    def create_widgets(self):
        self.menu_label = tk.Label(self.master, text="Coffee Shop Menu", font=("Arial", 16))
        self.menu_label.pack()

        self.menu_text = tk.Text(self.master, height=10, width=30)
        self.menu_text.pack()
        self.display_menu()

        self.item_entry = tk.Entry(self.master)
        self.item_entry.pack()

        self.add_button = tk.Button(self.master, text="Add to Order", command=self.add_to_order)
        self.add_button.pack()

        self.receipt_button = tk.Button(self.master, text="Print Receipt", command=self.print_receipt)
        self.receipt_button.pack()

    def display_menu(self):
        menu_str = ""
        for item, price in self.menu.items():
            menu_str += f"{item}: ${price:.2f}\n"
        self.menu_text.insert(tk.END, menu_str)

    def add_to_order(self):
        item = self.item_entry.get()
        item = item.capitalize()
        if item.capitalize() in self.menu:
            self.order.append(item)
            messagebox.showinfo("Success", f"{item} added to your order.")
        else:
            messagebox.showerror("Error", "Item not on the menu.")
        self.item_entry.delete(0, tk.END)

    def calculate_total(self):
        total = sum(self.menu[item] for item in self.order)
        return total

    def print_receipt(self):
        receipt = "Your Order:\n"
        for item in self.order:
            receipt += f"{item}: ${self.menu[item]:.2f}\n"
        receipt += f"Total: ${self.calculate_total():.2f}"
        messagebox.showinfo("Receipt", receipt)

if __name__ == "__main__":
    root = tk.Tk()
    app = CoffeeShop(root)
    root.mainloop()