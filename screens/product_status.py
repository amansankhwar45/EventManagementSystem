import tkinter as tk
import json
import os


REQUEST_FILE = "requests.json"


def product_status_screen(root, user_email):

    window = tk.Toplevel(root)
    window.title("Product Status")
    window.geometry("600x400")
    window.configure(bg="#f0f0f0")


    # MAIN PANEL
    panel = tk.Frame(window, bg="#d9d9d9", width=500, height=300)
    panel.place(relx=0.5, rely=0.5, anchor="center")


    # TITLE
    tk.Label(
        panel,
        text="Product Status",
        font=("Arial", 14, "bold"),
        bg="#d9d9d9"
    ).place(x=180, y=20)


    # HEADERS
    tk.Label(panel, text="Item Name", bg="#d9d9d9", font=("Arial", 11, "bold")).place(x=50, y=60)
    tk.Label(panel, text="Description", bg="#d9d9d9", font=("Arial", 11, "bold")).place(x=200, y=60)
    tk.Label(panel, text="Status", bg="#d9d9d9", font=("Arial", 11, "bold")).place(x=380, y=60)


    if not os.path.exists(REQUEST_FILE):

        tk.Label(panel, text="No Requests Found", bg="#d9d9d9").place(x=200, y=120)
        return


    with open(REQUEST_FILE, "r") as f:

        try:
            requests = json.load(f)
        except:
            requests = []


    y = 90

    found = False

    for req in requests:

        if req["user"] == user_email:

            found = True

            tk.Label(panel, text=req["item"], bg="#d9d9d9").place(x=50, y=y)
            tk.Label(panel, text=req["description"], bg="#d9d9d9").place(x=200, y=y)
            tk.Label(panel, text=req["status"], bg="#d9d9d9").place(x=380, y=y)

            y += 30


    if not found:

        tk.Label(panel, text="No Requests Found", bg="#d9d9d9").place(x=200, y=120)
