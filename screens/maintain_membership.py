import tkinter as tk
from tkinter import messagebox
import json
import os

FILE = "memberships.json"

# create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump([], f)


def maintain_membership_screen(root):

    window = tk.Toplevel(root)
    window.title("Maintain Membership")
    window.geometry("500x450")
    window.configure(bg="#f0f0f0")

    frame = tk.Frame(window, bg="white", bd=2, relief="ridge")
    frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=350)

    title = tk.Label(frame, text="Membership Management",
                     font=("Arial", 16, "bold"), bg="white")
    title.pack(pady=10)

    # fields
    tk.Label(frame, text="Membership ID", bg="white").pack()
    id_entry = tk.Entry(frame, width=30)
    id_entry.pack(pady=5)

    tk.Label(frame, text="Membership Name", bg="white").pack()
    name_entry = tk.Entry(frame, width=30)
    name_entry.pack(pady=5)

    tk.Label(frame, text="Price", bg="white").pack()
    price_entry = tk.Entry(frame, width=30)
    price_entry.pack(pady=5)

    tk.Label(frame, text="Duration", bg="white").pack()
    duration_entry = tk.Entry(frame, width=30)
    duration_entry.pack(pady=5)


    # ADD FUNCTION
    def add_membership():

        mid = id_entry.get()
        name = name_entry.get()
        price = price_entry.get()
        duration = duration_entry.get()

        if mid == "" or name == "":
            messagebox.showerror("Error", "Fill all fields")
            return

        with open(FILE, "r") as f:
            data = json.load(f)

        for m in data:
            if m["id"] == mid:
                messagebox.showerror("Error", "Membership exists")
                return

        data.append({
            "id": mid,
            "name": name,
            "price": price,
            "duration": duration
        })

        with open(FILE, "w") as f:
            json.dump(data, f, indent=4)

        messagebox.showinfo("Success", "Membership Added")


    # UPDATE FUNCTION
    def update_membership():

        mid = id_entry.get()

        with open(FILE, "r") as f:
            data = json.load(f)

        for m in data:
            if m["id"] == mid:

                m["name"] = name_entry.get()
                m["price"] = price_entry.get()
                m["duration"] = duration_entry.get()

                with open(FILE, "w") as f:
                    json.dump(data, f, indent=4)

                messagebox.showinfo("Success", "Membership Updated")
                return

        messagebox.showerror("Error", "Membership not found")


    # buttons
    tk.Button(frame, text="Add",
              width=15,
              bg="#4CAF50",
              fg="white",
              command=add_membership).pack(pady=10)

    tk.Button(frame, text="Update",
              width=15,
              bg="#2196F3",
              fg="white",
              command=update_membership).pack(pady=5)
