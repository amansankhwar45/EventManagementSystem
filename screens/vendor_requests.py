import tkinter as tk
import json
import os
from tkinter import messagebox


REQUEST_FILE = "requests.json"


def vendor_requests_screen(root):

    window = tk.Toplevel(root)
    window.title("Vendor Requests")
    window.geometry("700x450")
    window.configure(bg="#f0f0f0")


    panel = tk.Frame(window, bg="#d9d9d9", width=600, height=350)
    panel.place(relx=0.5, rely=0.5, anchor="center")


    tk.Label(
        panel,
        text="Requested Items",
        font=("Arial", 14, "bold"),
        bg="#d9d9d9"
    ).place(x=230, y=20)


    # Headers
    tk.Label(panel, text="User", bg="#d9d9d9").place(x=30, y=70)
    tk.Label(panel, text="Item", bg="#d9d9d9").place(x=150, y=70)
    tk.Label(panel, text="Description", bg="#d9d9d9").place(x=280, y=70)
    tk.Label(panel, text="Status", bg="#d9d9d9").place(x=430, y=70)


    if not os.path.exists(REQUEST_FILE):

        tk.Label(panel, text="No Requests Found", bg="#d9d9d9").place(x=240, y=150)
        return


    with open(REQUEST_FILE, "r") as f:

        try:
            requests = json.load(f)
        except:
            requests = []


    y = 100


    def update_status(index, new_status):

        requests[index]["status"] = new_status

        with open(REQUEST_FILE, "w") as f:
            json.dump(requests, f, indent=4)

        messagebox.showinfo("Success", f"Request {new_status}")

        window.destroy()
        vendor_requests_screen(root)


    for i, req in enumerate(requests):

        tk.Label(panel, text=req["user"], bg="#d9d9d9").place(x=30, y=y)

        tk.Label(panel, text=req["item"], bg="#d9d9d9").place(x=150, y=y)

        tk.Label(panel, text=req["description"], bg="#d9d9d9").place(x=280, y=y)

        tk.Label(panel, text=req["status"], bg="#d9d9d9").place(x=430, y=y)


        # Approve button
        tk.Button(
            panel,
            text="Approve",
            width=8,
            command=lambda idx=i: update_status(idx, "Approved")
        ).place(x=500, y=y-5)


        # Reject button
        tk.Button(
            panel,
            text="Reject",
            width=8,
            command=lambda idx=i: update_status(idx, "Rejected")
        ).place(x=580, y=y-5)


        y += 35
