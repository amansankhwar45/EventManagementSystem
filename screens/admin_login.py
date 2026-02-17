import tkinter as tk
from tkinter import messagebox
import json
import os

# import dashboard after login success
from screens.admin_dashboard import admin_dashboard_screen


def admin_login_screen(root):

    # New window
    login_window = tk.Toplevel(root)

    login_window.title("Admin Login")

    login_window.geometry("700x450")

    login_window.configure(bg="#e6e6e6")


    # Main Frame (Excel style gray box)
    frame = tk.Frame(
        login_window,
        bg="#cccccc",
        padx=40,
        pady=30
    )

    frame.place(relx=0.5, rely=0.5, anchor="center")


    # Title
    tk.Label(
        frame,
        text="Event Management System",
        font=("Arial", 16, "bold"),
        bg="#cccccc"
    ).grid(row=0, column=0, columnspan=2, pady=20)


    # Labels
    tk.Label(frame, text="Email", bg="#cccccc", font=("Arial", 12)).grid(row=1, column=0, pady=10, sticky="w")

    tk.Label(frame, text="Password", bg="#cccccc", font=("Arial", 12)).grid(row=2, column=0, pady=10, sticky="w")


    # Entry fields
    email_entry = tk.Entry(frame, width=30)
    email_entry.grid(row=1, column=1, pady=10)

    password_entry = tk.Entry(frame, width=30, show="*")
    password_entry.grid(row=2, column=1, pady=10)


    # Login function
    def login_action():

        email = email_entry.get()

        password = password_entry.get()


        if email == "" or password == "":

            messagebox.showerror("Error", "All fields required")

            return


        if not os.path.exists("admins.json"):

            messagebox.showerror("Error", "No admin found")

            return


        with open("admins.json", "r") as f:

            admins = json.load(f)


        for admin in admins:

            if admin["email"] == email and admin["password"] == password:

                messagebox.showinfo("Success", "Login Successful")

                login_window.destroy()

                admin_dashboard_screen(root)

                return


        messagebox.showerror("Error", "Invalid Email or Password")


    # Login Button
    tk.Button(
        frame,
        text="Login",
        width=20,
        height=2,
        command=login_action
    ).grid(row=3, column=0, columnspan=2, pady=20)
