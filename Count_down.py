import tkinter as tk

def start_countdown():
    try:
        my_time = int(entry.get())
        if my_time <= 0:
            raise ValueError
    except ValueError:
        label.config(text="Enter a positive integer!")
        return
    
    entry.config(state='disabled') 
    button.config(state='disabled')
    count_down(my_time)

def count_down(current):
    if current > 0:
        hours = current // 3600
        minutes = (current // 60) % 60
        seconds = current % 60
        label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")
        root.after(1000, count_down, current - 1)
    else:
        label.config(text="It's Over Motherfucker")
        entry.config(state='normal') 
        button.config(state='normal')

root = tk.Tk()
root.title("Countdown Timer")
root.geometry("300x200") 

entry = tk.Entry(root, justify='center', font=("Helvetica", 16))
entry.pack(pady=10)
entry.insert(0, "Enter seconds")
entry.bind("<FocusIn>", lambda e: entry.delete(0, tk.END)) 

button = tk.Button(root, text="Start Countdown", command=start_countdown, font=("Helvetica", 12))
button.pack(pady=5)

label = tk.Label(root, text="", font=("Helvetica", 48), fg="blue")
label.pack(pady=10)

root.mainloop()