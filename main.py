import tkinter as tk
from tkinter import messagebox
import time

def simulate_online_check(pin):
    correct_pin = "9732"
    time.sleep(0.01)
    return pin == correct_pin

def crack_pin():
    length = pin_length_var.get()
    if length not in [4, 6]:
        messagebox.showerror("❌ Error", "PIN length must be 4 or 6")
        return

    status_label.config(text="🔍 Cracking in progress...")
    root.update()

    start_time = time.time()
    attempts = 0
    found = False

    max_attempts = 10 ** length

    for i in range(max_attempts):
        pin = str(i).zfill(length)
        attempts += 1

        if simulate_online_check(pin):
            found = True
            status_label.config(text=f"✅ PIN Found: {pin}")
            break

        if i % 1000 == 0:
            progress_label.config(text=f"🔁 Tried: {i} pins")
            root.update()

    end_time = time.time()
    duration = round(end_time - start_time, 2)

    if not found:
        status_label.config(text="❌ PIN not found.")
    time_label.config(text=f"⏱️ Time: {duration}s | Attempts: {attempts}")
    root.update()

root = tk.Tk()
root.title("🔐 c_re | GUI PIN Cracker")
root.geometry("350x250")
root.configure(bg="#1e1e1e")

title = tk.Label(root, text="🔐 c_re PIN Cracker", fg="cyan", bg="#1e1e1e", font=("Helvetica", 16))
title.pack(pady=10)

pin_length_var = tk.IntVar(value=4)

length_frame = tk.Frame(root, bg="#1e1e1e")
length_frame.pack(pady=5)

tk.Label(length_frame, text="PIN Length:", fg="white", bg="#1e1e1e").pack(side=tk.LEFT)
tk.Radiobutton(length_frame, text="4-digit", variable=pin_length_var, value=4, fg="white", bg="#1e1e1e").pack(side=tk.LEFT)
tk.Radiobutton(length_frame, text="6-digit", variable=pin_length_var, value=6, fg="white", bg="#1e1e1e").pack(side=tk.LEFT)

start_button = tk.Button(root, text="🚀 Start Cracking", command=crack_pin, bg="green", fg="white", width=20)
start_button.pack(pady=10)

status_label = tk.Label(root, text="⚙️ Status: Idle", fg="orange", bg="#1e1e1e", font=("Helvetica", 12))
status_label.pack(pady=5)

progress_label = tk.Label(root, text="", fg="lightgray", bg="#1e1e1e")
progress_label.pack()

time_label = tk.Label(root, text="", fg="lightblue", bg="#1e1e1e")
time_label.pack()

root.mainloop()
