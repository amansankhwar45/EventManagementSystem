import tkinter as tk
from tkinter import messagebox
import json
import os


def admin_signup_screen(root):

    # New window
    signup_window = tk.Toplevel(root)

    signup_window.title("Admin Signup")

    signup_window.geometry("700x500")

    signup_window.configure(bg="#e6e6e6")


    # Main Frame (Excel style gray box)
    frame = tk.Frame(
        signup_window,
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
    tk.Label(frame, text="Name", bg="#cccccc", font=("Arial", 12)).grid(row=1, column=0, pady=10, sticky="w")
    tk.Label(frame, text="Email", bg="#cccccc", font=("Arial", 12)).grid(row=2, column=0, pady=10, sticky="w")
    tk.Label(frame, text="Password", bg="#cccccc", font=("Arial", 12)).grid(row=3, column=0, pady=10, sticky="w")
    tk.Label(frame, text="Category", bg="#cccccc", font=("Arial", 12)).grid(row=4, column=0, pady=10, sticky="w")


    # Entry fields
    name_entry = tk.Entry(frame, width=30)
    name_entry.grid(row=1, column=1, pady=10)

    email_entry = tk.Entry(frame, width=30)
    email_entry.grid(row=2, column=1, pady=10)

    password_entry = tk.Entry(frame, width=30, show="*")
    password_entry.grid(row=3, column=1, pady=10)


    # Category dropdown
    category_var = tk.StringVar()

    category_var.set("Select Category")

    category_dropdown = tk.OptionMenu(
        frame,
        category_var,
        "Catering",
        "Florist",
        "Decoration",
        "Lighting"
    )

    category_dropdown.config(width=25)

    category_dropdown.grid(row=4, column=1, pady=10)


    # Signup function
    def signup_action():

        name = name_entry.get()

        email = email_entry.get()

        password = password_entry.get()

        category = category_var.get()


        if name == "" or email == "" or password == "" or category == "Select Category":

            messagebox.showerror("Error", "All fields required")

            return


        admin = {

            "name": name,

            "email": email,

            "password": password,

            "category": category

        }


        if os.path.exists("admins.json"):

            with open("admins.json", "r") as f:

                data = json.load(f)

        else:

            data = []


        data.append(admin)


        with open("admins.json", "w") as f:

            json.dump(data, f, indent=4)


        messagebox.showinfo("Success", "Admin Signup Successful")

        signup_window.destroy()


    # Signup Button
    tk.Button(
        frame,
        text="Sign Up",
        width=20,
        height=2,
        command=signup_action
    ).grid(row=5, column=0, columnspan=2, pady=20)
