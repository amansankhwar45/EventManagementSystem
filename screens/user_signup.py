import tkinter as tk
from tkinter import messagebox
import json
import os

USER_FILE = "users.json"


def user_signup_screen(root):

    window = tk.Toplevel(root)
    window.title("User Signup")
    window.geometry("500x400")
    window.configure(bg="#f0f0f0")

    panel = tk.Frame(window, bg="#d9d9d9", width=350, height=280)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(panel, text="User Signup", font=("Arial", 16, "bold"),
             bg="#d9d9d9").place(x=110, y=20)

    tk.Label(panel, text="Name:", bg="#d9d9d9").place(x=40, y=80)
    name_entry = tk.Entry(panel, width=25)
    name_entry.place(x=140, y=80)

    tk.Label(panel, text="Email:", bg="#d9d9d9").place(x=40, y=120)
    email_entry = tk.Entry(panel, width=25)
    email_entry.place(x=140, y=120)

    tk.Label(panel, text="Password:", bg="#d9d9d9").place(x=40, y=160)
    password_entry = tk.Entry(panel, width=25, show="*")
    password_entry.place(x=140, y=160)

    def signup():

        name = name_entry.get()
        email = email_entry.get()
        password = password_entry.get()

        if name == "" or email == "" or password == "":
            messagebox.showerror("Error", "All fields required")
            return

        if os.path.exists(USER_FILE):
            with open(USER_FILE, "r") as f:
                try:
                    users = json.load(f)
                except:
                    users = []
        else:
            users = []

        for user in users:
            if user["email"] == email:
                messagebox.showerror("Error", "User already exists")
                return

        users.append({
            "name": name,
            "email": email,
            "password": password
        })

        with open(USER_FILE, "w") as f:
            json.dump(users, f, indent=4)

        messagebox.showinfo("Success", "Signup successful")
        window.destroy()

    tk.Button(panel, text="Signup", width=20,
              command=signup).place(x=100, y=220)
