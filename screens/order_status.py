import tkinter as tk
import json
import os


ORDER_FILE = "orders.json"


def order_status_screen(root, user_email):

    window = tk.Toplevel(root)
    window.title("Order Status")
    window.geometry("700x450")
    window.configure(bg="#f0f0f0")


    # MAIN PANEL
    panel = tk.Frame(window, bg="#d9d9d9", width=600, height=350)
    panel.place(relx=0.5, rely=0.5, anchor="center")


    # TITLE
    tk.Label(
        panel,
        text="Order Status",
        font=("Arial", 14, "bold"),
        bg="#d9d9d9"
    ).place(x=240, y=20)


    # HEADERS
    headers = ["Name", "City", "Payment", "Status"]

    x_positions = [50, 200, 320, 450]

    for i in range(len(headers)):

        tk.Label(
            panel,
            text=headers[i],
            font=("Arial", 11, "bold"),
            bg="#d9d9d9"
        ).place(x=x_positions[i], y=70)


    if not os.path.exists(ORDER_FILE):

        tk.Label(panel, text="No Orders Found", bg="#d9d9d9").place(x=250, y=150)
        return


    with open(ORDER_FILE, "r") as f:

        try:
            orders = json.load(f)
        except:
            orders = []


    y = 110

    found = False


    for order in orders:

        if order["user"] == user_email:

            found = True

            tk.Label(panel, text=order["name"], bg="#d9d9d9").place(x=50, y=y)

            tk.Label(panel, text=order["city"], bg="#d9d9d9").place(x=200, y=y)

            tk.Label(panel, text=order["payment"], bg="#d9d9d9").place(x=320, y=y)

            tk.Label(panel, text=order["status"], bg="#d9d9d9").place(x=450, y=y)

            y += 30


    if not found:

        tk.Label(panel, text="No Orders Found", bg="#d9d9d9").place(x=250, y=150)
