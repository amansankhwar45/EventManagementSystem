import tkinter as tk
from tkinter import messagebox
import json
import os

# import vendor dashboard
from screens.vendor_dashboard import vendor_dashboard_screen


VENDOR_FILE = "vendors.json"


def vendor_login_screen(root):

    login_window = tk.Toplevel(root)
    login_window.title("Vendor Login")
    login_window.geometry("400x300")
    login_window.configure(bg="#f0f0f0")


    panel = tk.Frame(
        login_window,
        bg="#d0d0d0",
        bd=2,
        relief="ridge"
    )

    panel.place(
        relx=0.5,
        rely=0.5,
        anchor="center",
        width=300,
        height=200
    )


    # TITLE
    tk.Label(
        panel,
        text="Vendor Login",
        font=("Arial", 16, "bold"),
        bg="#d0d0d0"
    ).pack(pady=10)


    # EMAIL
    tk.Label(panel, text="Email", bg="#d0d0d0").pack()
    email_entry = tk.Entry(panel, width=25)
    email_entry.pack(pady=5)


    # PASSWORD
    tk.Label(panel, text="Password", bg="#d0d0d0").pack()
    password_entry = tk.Entry(panel, width=25, show="*")
    password_entry.pack(pady=5)


    # LOGIN FUNCTION
    def login_vendor():

        email = email_entry.get()
        password = password_entry.get()

        if email == "" or password == "":
            messagebox.showerror("Error", "Fill all fields")
            return


        if not os.path.exists(VENDOR_FILE):

            messagebox.showerror("Error", "No vendors registered")
            return


        with open(VENDOR_FILE, "r") as f:

            try:
                vendors = json.load(f)
            except:
                vendors = []


        for vendor in vendors:

            if vendor["email"] == email:

                messagebox.showinfo("Success", "Login Successful")

                login_window.destroy()

                vendor_dashboard_screen(root, email)

                return


        messagebox.showerror("Error", "Invalid vendor email")


    # LOGIN BUTTON
    tk.Button(
        panel,
        text="Login",
        width=12,
        command=login_vendor
    ).pack(pady=10)
