import tkinter as tk
from datetime import datetime, timedelta

class Stopwatch:
    def __init__(self, master):
        self.master = master
        self.master.title("Stopwatch")
        self.master.geometry("400x200")
        
        self.time = timedelta()
        self.running = False
        
        self.create_widgets()

    def create_widgets(self):
        # Time display
        self.label = tk.Label(self.master, text=self.time, font=('Arial', 30, 'bold'))
        self.label.pack(pady=10)

        # Buttons frame
        self.button_frame = tk.Frame(self.master)
        self.button_frame.pack(pady=20)

        # Start button
        self.start_button = tk.Button(self.button_frame, text='Start', command=self.start, font=('Arial', 12))
        self.start_button.pack(side=tk.LEFT, padx=5)

        # Stop button
        self.stop_button = tk.Button(self.button_frame, text='Stop', command=self.stop, font=('Arial', 12))
        self.stop_button.pack(side=tk.LEFT, padx=5)
        self.stop_button.config(state=tk.DISABLED)

        # Reset button
        self.reset_button = tk.Button(self.button_frame, text='Reset', command=self.reset, font=('Arial', 12))
        self.reset_button.pack(side=tk.LEFT, padx=5)

        # Lap times frame
        self.lap_frame = tk.Frame(self.master)
        self.lap_frame.pack(pady=10)

        # Lap button
        self.lap_button = tk.Button(self.lap_frame, text='Lap', command=self.lap, font=('Arial', 12))
        self.lap_button.pack()
        self.lap_button.config(state=tk.DISABLED)

        # Lap times display
        self.lap_times = tk.Listbox(self.lap_frame, height=3, font=('Arial', 10))
        self.lap_times.pack()

    def update(self):
        if self.running:
            self.time += timedelta(milliseconds=10)
            self.label.config(text=str(self.time)[:-5])  # Remove microseconds
            self.master.after(10, self.update)

    def start(self):
        self.running = True
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.lap_button.config(state=tk.NORMAL)
        self.update()

    def stop(self):
        self.running = False
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.lap_button.config(state=tk.DISABLED)

    def reset(self):
        self.running = False
        self.time = timedelta()
        self.label.config(text=str(self.time)[:-5])
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.lap_button.config(state=tk.DISABLED)
        self.lap_times.delete(0, tk.END)

    def lap(self):
        self.lap_times.insert(0, str(self.time)[:-5])

if __name__ == "__main__":
    root = tk.Tk()
    app = Stopwatch(root)
    root.mainloop()