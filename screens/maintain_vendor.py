import tkinter as tk
from tkinter import messagebox
import json
import os

VENDOR_FILE = "vendors.json"


def maintain_vendor_screen(root):

    window = tk.Toplevel(root)
    window.title("Maintain Vendor")
    window.geometry("500x500")
    window.configure(bg="#f0f0f0")

    panel = tk.Frame(window, bg="#d9d9d9", width=350, height=350)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    # Title
    tk.Label(
        panel,
        text="Add Vendor",
        font=("Arial", 16, "bold"),
        bg="#d9d9d9"
    ).place(x=120, y=20)

    # Name
    tk.Label(panel, text="Vendor Name:", bg="#d9d9d9").place(x=30, y=70)
    name_entry = tk.Entry(panel, width=25)
    name_entry.place(x=150, y=70)

    # Email
    tk.Label(panel, text="Email:", bg="#d9d9d9").place(x=30, y=110)
    email_entry = tk.Entry(panel, width=25)
    email_entry.place(x=150, y=110)

    # Phone
    tk.Label(panel, text="Phone:", bg="#d9d9d9").place(x=30, y=150)
    phone_entry = tk.Entry(panel, width=25)
    phone_entry.place(x=150, y=150)

    # Company
    tk.Label(panel, text="Company:", bg="#d9d9d9").place(x=30, y=190)
    company_entry = tk.Entry(panel, width=25)
    company_entry.place(x=150, y=190)

    # Password
    tk.Label(panel, text="Password:", bg="#d9d9d9").place(x=30, y=230)
    password_entry = tk.Entry(panel, width=25, show="*")
    password_entry.place(x=150, y=230)

    # Status dropdown
    tk.Label(panel, text="Status:", bg="#d9d9d9").place(x=30, y=270)

    status_var = tk.StringVar()
    status_var.set("Pending")

    status_menu = tk.OptionMenu(panel, status_var, "Pending", "Approved", "Rejected")
    status_menu.place(x=150, y=265)

    # Save function
    def save_vendor():

        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        company = company_entry.get()
        password = password_entry.get()
        status = status_var.get()

        if name == "" or email == "" or password == "":
            messagebox.showerror("Error", "Please fill required fields")
            return

        vendor = {
            "name": name,
            "email": email,
            "phone": phone,
            "company": company,
            "password": password,
            "status": status
        }

        # Load existing vendors
        if os.path.exists(VENDOR_FILE):

            try:
                with open(VENDOR_FILE, "r") as f:
                    data = json.load(f)

            except:
                data = []

        else:
            data = []

        data.append(vendor)

        with open(VENDOR_FILE, "w") as f:
            json.dump(data, f, indent=4)

        messagebox.showinfo("Success", "Vendor added successfully")

        window.destroy()

    # Save Button
    tk.Button(
        panel,
        text="Save Vendor",
        width=20,
        command=save_vendor
    ).place(x=110, y=310)
