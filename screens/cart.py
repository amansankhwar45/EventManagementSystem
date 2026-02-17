import tkinter as tk
import json
import os


PRODUCT_FILE = "products.json"


def cart_screen(root, user_email):

    window = tk.Toplevel(root)
    window.title("Cart")
    window.geometry("600x400")
    window.configure(bg="#f0f0f0")


    panel = tk.Frame(window, bg="#d9d9d9", width=500, height=300)
    panel.place(relx=0.5, rely=0.5, anchor="center")


    tk.Label(
        panel,
        text="Cart Items",
        font=("Arial", 14, "bold"),
        bg="#d9d9d9"
    ).place(x=180, y=20)


    if not os.path.exists(PRODUCT_FILE):

        tk.Label(panel, text="No Products Found", bg="#d9d9d9").place(x=180, y=150)
        return


    with open(PRODUCT_FILE, "r") as f:

        try:
            products = json.load(f)
        except:
            products = []


    y = 70

    for product in products:

        tk.Label(
            panel,
            text=product["name"],
            bg="#d9d9d9"
        ).place(x=80, y=y)

        tk.Label(
            panel,
            text="₹ " + str(product["price"]),
            bg="#d9d9d9"
        ).place(x=300, y=y)

        y += 30
