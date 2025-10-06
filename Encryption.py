from cryptography.fernet import Fernet
import tkinter as tk
from tkinter import messagebox

class PasswordEncryptor:
    def __init__(self, master):
        self.master = master
        self.master.title("Password Encryptor/Decryptor")
        
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

        self.create_widgets()

    def create_widgets(self):
        self.password_label = tk.Label(self.master, text="Enter Password:", font=("Arial", 14))
        self.password_label.pack(pady=10)

        self.password_entry = tk.Entry(self.master, show="*", font=("Arial", 14))
        self.password_entry.pack(pady=10)

        self.encrypt_button = tk.Button(self.master, text="Encrypt", command=self.encrypt_password, font=("Arial", 14))
        self.encrypt_button.pack(pady=10)

        self.decrypt_button = tk.Button(self.master, text="Decrypt", command=self.decrypt_password, font=("Arial", 14))
        self.decrypt_button.pack(pady=10)

        self.result_label = tk.Label(self.master, text="", font=("Arial", 14))
        self.result_label.pack(pady=20)

    def encrypt_password(self):
        password = self.password_entry.get().encode()
        encrypted_password = self.cipher.encrypt(password)
        self.result_label.config(text=f"Encrypted: {encrypted_password.decode()}")

    def decrypt_password(self):
        encrypted_password = self.result_label.cget("text").replace("Encrypted: ", "").encode()
        try:
            decrypted_password = self.cipher.decrypt(encrypted_password)
            self.result_label.config(text=f"Decrypted: {decrypted_password.decode()}")
        except Exception as e:
            messagebox.showerror("Error", "Invalid encrypted password.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordEncryptor(root)
    root.mainloop()