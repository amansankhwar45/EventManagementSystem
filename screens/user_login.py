import tkinter as tk
from tkinter import messagebox
import json
import os

from screens.user_dashboard import user_dashboard_screen
from screens.user_signup import user_signup_screen

USERS_FILE = "users.json"


def user_login_screen(root):

    window = tk.Toplevel(root)
    window.title("User Login")
    window.geometry("500x400")
    window.configure(bg="#f0f0f0")

    panel = tk.Frame(window, bg="#d9d9d9", width=350, height=300)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        panel,
        text="User Login",
        font=("Arial", 16, "bold"),
        bg="#d9d9d9"
    ).place(x=120, y=20)

    # EMAIL
    tk.Label(panel, text="Email", bg="#d9d9d9").place(x=40, y=80)
    email_entry = tk.Entry(panel, width=25)
    email_entry.place(x=140, y=80)

    # PASSWORD
    tk.Label(panel, text="Password", bg="#d9d9d9").place(x=40, y=120)
    password_entry = tk.Entry(panel, width=25, show="*")
    password_entry.place(x=140, y=120)

    def login():

        email = email_entry.get()
        password = password_entry.get()

        if email == "" or password == "":
            messagebox.showerror("Error", "All fields required")
            return

        if not os.path.exists(USERS_FILE):
            messagebox.showerror("Error", "No users found")
            return

        with open(USERS_FILE, "r") as f:

            try:
                users = json.load(f)
            except:
                users = []

        for user in users:

            if user["email"] == email and user["password"] == password:

                messagebox.showinfo("Success", "Login Successful")

                window.destroy()

                user_dashboard_screen(root, email)

                return

        messagebox.showerror("Error", "Invalid email or password")

    # LOGIN BUTTON
    tk.Button(
        panel,
        text="Login",
        width=15,
        command=login
    ).place(x=120, y=170)

    # SIGNUP BUTTON
    tk.Button(
        panel,
        text="Signup",
        width=15,
        command=lambda: user_signup_screen(root)
    ).place(x=120, y=210)

    # BACK
    tk.Button(
        panel,
        text="Back",
        width=10,
        command=window.destroy
    ).place(x=130, y=250)
