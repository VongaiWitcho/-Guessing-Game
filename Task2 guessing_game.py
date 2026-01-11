import tkinter as tk
import random
from tkinter import messagebox

number = random.randint(1, 100)
attempts = 0

def check_guess():
    global attempts
    try:
        guess = int(entry.get())
        attempts += 1

        if guess < number:
            label_result.config(text="Too Low! Clear and try again")
        elif guess > number:
            label_result.config(text="Too High! Clear and try again")
        else:
            messagebox.showinfo("Win", f"Correct! Attempts: {attempts}")
            app.destroy()
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

app = tk.Tk()
app.title("Guessing Game")

tk.Label(app, text="Guess a number (1-100)").pack()
entry = tk.Entry(app)
entry.pack()

tk.Button(app, text="Check", command=check_guess).pack()
label_result = tk.Label(app, text="")
label_result.pack()

app.mainloop()
