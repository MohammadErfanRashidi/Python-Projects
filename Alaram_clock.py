import tkinter as tk
from tkinter import messagebox
import time
from datetime import datetime
import winsound

class AlarmClock:
    def __init__(self, master):
        self.master = master
        self.master.title("Alarm Clock")
        self.alarm_time = None
        self.alarm_active = False
        
        self.create_widgets()
        self.update_clock()

    def create_widgets(self):
        # Current time display
        self.time_label = tk.Label(self.master, text="", font=("Arial", 24))
        self.time_label.pack(pady=20)

        # Alarm entry frame
        self.entry_frame = tk.Frame(self.master)
        self.entry_frame.pack(pady=20)

        # Hours entry
        tk.Label(self.entry_frame, text="Hour (24h):", font=("Arial", 12)).pack(side=tk.LEFT)
        self.hour_entry = tk.Entry(self.entry_frame, width=3, font=("Arial", 12))
        self.hour_entry.pack(side=tk.LEFT, padx=5)

        # Minutes entry
        tk.Label(self.entry_frame, text="Min:", font=("Arial", 12)).pack(side=tk.LEFT)
        self.minute_entry = tk.Entry(self.entry_frame, width=3, font=("Arial", 12))
        self.minute_entry.pack(side=tk.LEFT, padx=5)

        # Set alarm button
        self.set_button = tk.Button(self.master, text="Set Alarm", command=self.set_alarm, font=("Arial", 12))
        self.set_button.pack(pady=10)

        # Stop alarm button
        self.stop_button = tk.Button(self.master, text="Stop Alarm", command=self.stop_alarm, font=("Arial", 12))
        self.stop_button.pack(pady=10)
        self.stop_button.config(state=tk.DISABLED)

        # Alarm status
        self.status_label = tk.Label(self.master, text="No alarm set", font=("Arial", 12))
        self.status_label.pack(pady=10)

    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.time_label.config(text=current_time)
        
        if self.alarm_active and self.alarm_time:
            current_hour = int(time.strftime("%H"))
            current_minute = int(time.strftime("%M"))
            alarm_hour, alarm_minute = self.alarm_time
            
            if current_hour == alarm_hour and current_minute == alarm_minute:
                self.trigger_alarm()
        
        self.master.after(1000, self.update_clock)

    def set_alarm(self):
        try:
            hour = int(self.hour_entry.get())
            minute = int(self.minute_entry.get())
            
            if 0 <= hour <= 23 and 0 <= minute <= 59:
                self.alarm_time = (hour, minute)
                self.alarm_active = True
                self.status_label.config(text=f"Alarm set for {hour:02d}:{minute:02d}")
                self.stop_button.config(state=tk.NORMAL)
                self.set_button.config(state=tk.DISABLED)
            else:
                messagebox.showerror("Error", "Invalid time format")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")

    def stop_alarm(self):
        self.alarm_active = False
        self.alarm_time = None
        self.status_label.config(text="No alarm set")
        self.stop_button.config(state=tk.DISABLED)
        self.set_button.config(state=tk.NORMAL)
        self.hour_entry.delete(0, tk.END)
        self.minute_entry.delete(0, tk.END)

    def trigger_alarm(self):
        self.alarm_active = False
        messagebox.showinfo("Alarm", "Time to wake up!")
        winsound.Beep(1000, 1000)  # Frequency: 1000Hz, Duration: 1000ms
        self.stop_alarm()

if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmClock(root)
    root.mainloop()