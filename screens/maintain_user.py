import tkinter as tk
from tkinter import messagebox
import json
import os


USER_FILE = "users.json"


def maintain_user_screen(root):

    window = tk.Toplevel(root)
    window.title("Maintain User")
    window.geometry("600x500")
    window.configure(bg="#f0f0f0")


    panel = tk.Frame(window, bg="#d0d0d0", bd=2, relief="ridge")
    panel.place(relx=0.5, rely=0.5, anchor="center", width=450, height=400)


    title = tk.Label(
        panel,
        text="Maintain User",
        font=("Arial", 16, "bold"),
        bg="#d0d0d0"
    )
    title.pack(pady=10)


    # NAME
    tk.Label(panel, text="User Name", bg="#d0d0d0").pack()
    name_entry = tk.Entry(panel, width=30)
    name_entry.pack(pady=5)


    # EMAIL
    tk.Label(panel, text="Email", bg="#d0d0d0").pack()
    email_entry = tk.Entry(panel, width=30)
    email_entry.pack(pady=5)


    # PHONE
    tk.Label(panel, text="Phone", bg="#d0d0d0").pack()
    phone_entry = tk.Entry(panel, width=30)
    phone_entry.pack(pady=5)


    # PASSWORD
    tk.Label(panel, text="Password", bg="#d0d0d0").pack()
    password_entry = tk.Entry(panel, width=30, show="*")
    password_entry.pack(pady=5)



    # SAVE USER FUNCTION
    def save_user():

        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        password = password_entry.get()

        if name == "" or email == "":
            messagebox.showerror("Error", "Name and Email required")
            return


        user = {
            "name": name,
            "email": email,
            "phone": phone,
            "password": password
        }


        if os.path.exists(USER_FILE):

            with open(USER_FILE, "r") as f:

                try:
                    data = json.load(f)
                except:
                    data = []

        else:
            data = []


        data.append(user)


        with open(USER_FILE, "w") as f:
            json.dump(data, f, indent=4)


        messagebox.showinfo("Success", "User saved")


        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)



    # SAVE BUTTON
    tk.Button(
        panel,
        text="Save User",
        width=15,
        bg="white",
        command=save_user
    ).pack(pady=15)
