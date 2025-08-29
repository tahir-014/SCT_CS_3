import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import string

# Function to check password strength
def check_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(char.islower() for char in password):
        strength += 1
    if any(char.isupper() for char in password):
        strength += 1
    if any(char.isdigit() for char in password):
        strength += 1
    if any(char in string.punctuation for char in password):
        strength += 1

    return strength

# Function for button
def check_password():
    pwd = entry.get()
    if not pwd:
        messagebox.showwarning("Input Error", "Please enter a password")
        return
    
    strength = check_strength(pwd)
    percentage = strength * 20

    # Update progress bar
    progress['value'] = percentage
    
    # Update text + bar color
    if strength == 0:
        result_label.config(text="Very Weak ❌", fg="red")
        style.configure("green.Horizontal.TProgressbar", foreground="red", background="red")
    elif strength == 1 or strength == 2:
        result_label.config(text="Weak ⚠️", fg="orange")
        style.configure("green.Horizontal.TProgressbar", foreground="orange", background="orange")
    elif strength == 3:
        result_label.config(text="Moderate 🙂", fg="yellow")
        style.configure("green.Horizontal.TProgressbar", foreground="yellow", background="yellow")
    elif strength == 4:
        result_label.config(text="Strong ✅", fg="lightgreen")
        style.configure("green.Horizontal.TProgressbar", foreground="lightgreen", background="lightgreen")
    elif strength == 5:
        result_label.config(text="Very Strong 🔒", fg="green")
        style.configure("green.Horizontal.TProgressbar", foreground="green", background="green")

# Tkinter UI
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("450x320")
root.config(bg="#1e1e2f")

title = tk.Label(root, text="🔑 Password Strength Checker", font=("Arial", 15, "bold"), fg="white", bg="#1e1e2f")
title.pack(pady=10)

entry = tk.Entry(root, show="*", font=("Arial", 12), width=30, justify="center")
entry.pack(pady=10)

btn = tk.Button(root, text="Check Strength", font=("Arial", 12, "bold"), command=check_password, bg="#4CAF50", fg="white")
btn.pack(pady=10)

# Progress bar style
style = ttk.Style(root)
style.theme_use("clam")
style.configure("green.Horizontal.TProgressbar", troughcolor="#2e2e3e", background="red")

progress = ttk.Progressbar(root, orient="horizontal", length=320, mode="determinate", maximum=100, style="green.Horizontal.TProgressbar")
progress.pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 13, "bold"), fg="cyan", bg="#1e1e2f")
result_label.pack(pady=20)

root.mainloop()
