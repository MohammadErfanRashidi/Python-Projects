import tkinter as tk
import time
from datetime import datetime

class DigitalClock:
    def __init__(self, master):
        self.master = master
        self.master.title("Digital Clock")
        self.master.geometry("400x200")
        
        # Create main display
        self.time_label = tk.Label(self.master, font=('Arial', 50, 'bold'), bg='black', fg='green')
        self.time_label.pack(fill=tk.BOTH, expand=1)
        
        # Create date display
        self.date_label = tk.Label(self.master, font=('Arial', 20), bg='black', fg='green')
        self.date_label.pack(fill=tk.BOTH)
        
        # Update the clock
        self.update_clock()

    def update_clock(self):
        # Get current time and date
        current_time = time.strftime('%H:%M:%S')
        current_date = datetime.now().strftime('%B %d, %Y')
        
        # Update display
        self.time_label.config(text=current_time)
        self.date_label.config(text=current_date)
        
        # Schedule next update
        self.master.after(1000, self.update_clock)

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg='black')
    app = DigitalClock(root)
    root.mainloop()