import tkinter as tk
from tkinter import messagebox
import json
import os

REQUEST_FILE = "requests.json"


def request_item_screen(root, user_email):

    window = tk.Toplevel(root)
    window.title("Request Item")
    window.geometry("500x400")
    window.config(bg="#f0f0f0")

    panel = tk.Frame(window, bg="#d9d9d9", width=350, height=300)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(panel, text="Request New Item",
             font=("Arial", 14, "bold"),
             bg="#d9d9d9").place(x=90, y=10)


    tk.Label(panel, text="Item Name", bg="#d9d9d9").place(x=40, y=60)
    item_entry = tk.Entry(panel, width=25)
    item_entry.place(x=140, y=60)


    tk.Label(panel, text="Details", bg="#d9d9d9").place(x=40, y=100)
    details_entry = tk.Entry(panel, width=25)
    details_entry.place(x=140, y=100)


    def submit_request():

        item = item_entry.get()
        details = details_entry.get()

        if item == "" or details == "":
            messagebox.showerror("Error", "All fields required")
            return


        request = {
            "user_email": user_email,
            "item": item,
            "details": details,
            "status": "Pending"
        }


        if os.path.exists(REQUEST_FILE):

            try:
                with open(REQUEST_FILE, "r") as f:
                    data = json.load(f)
            except:
                data = []
        else:
            data = []


        data.append(request)


        with open(REQUEST_FILE, "w") as f:
            json.dump(data, f, indent=4)


        messagebox.showinfo("Success", "Request Submitted")

        window.destroy()


    tk.Button(panel,
              text="Submit Request",
              width=18,
              height=2,
              command=submit_request
              ).place(x=110, y=160)
