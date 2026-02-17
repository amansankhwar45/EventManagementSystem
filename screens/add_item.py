import tkinter as tk
from tkinter import messagebox
import json
import os

PRODUCT_FILE = "products.json"


def add_item_screen(root, vendor_email):

    window = tk.Toplevel(root)
    window.title("Add Item")
    window.geometry("500x450")
    window.configure(bg="#f0f0f0")

    panel = tk.Frame(window, bg="#d9d9d9", width=350, height=300)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    # Title
    tk.Label(
        panel,
        text="Add Product",
        font=("Arial", 16, "bold"),
        bg="#d9d9d9"
    ).place(x=110, y=20)

    # Product Name
    tk.Label(panel, text="Product Name:", bg="#d9d9d9").place(x=30, y=70)
    name_entry = tk.Entry(panel, width=25)
    name_entry.place(x=150, y=70)

    # Price
    tk.Label(panel, text="Price:", bg="#d9d9d9").place(x=30, y=110)
    price_entry = tk.Entry(panel, width=25)
    price_entry.place(x=150, y=110)

    # Quantity
    tk.Label(panel, text="Quantity:", bg="#d9d9d9").place(x=30, y=150)
    qty_entry = tk.Entry(panel, width=25)
    qty_entry.place(x=150, y=150)

    # Save function
    def save_product():

        name = name_entry.get()
        price = price_entry.get()
        qty = qty_entry.get()

        if name == "" or price == "" or qty == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        product = {

            "name": name,
            "price": price,
            "quantity": qty,
            "vendor": vendor_email,
            "status": "Pending"
        }

        # Load existing
        if os.path.exists(PRODUCT_FILE):

            try:
                with open(PRODUCT_FILE, "r") as f:
                    data = json.load(f)
            except:
                data = []

        else:
            data = []

        data.append(product)

        with open(PRODUCT_FILE, "w") as f:
            json.dump(data, f, indent=4)

        messagebox.showinfo("Success", "Product added successfully")

        window.destroy()

    # Save button
    tk.Button(
        panel,
        text="Save Product",
        width=20,
        command=save_product
    ).place(x=110, y=220)
