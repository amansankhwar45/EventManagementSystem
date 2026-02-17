import tkinter as tk
from tkinter import messagebox
import json
import os

from screens.success import success_screen


ORDER_FILE = "orders.json"


def checkout_screen(root, user_email):

    checkout = tk.Toplevel(root)
    checkout.title("Checkout")
    checkout.geometry("700x500")
    checkout.configure(bg="#f0f0f0")


    # Main panel (Excel style)
    panel = tk.Frame(checkout, bg="#d9d9d9", width=500, height=400)
    panel.place(relx=0.5, rely=0.5, anchor="center")


    # Title
    tk.Label(
        panel,
        text="Checkout Details",
        font=("Arial", 14, "bold"),
        bg="#d9d9d9"
    ).place(x=170, y=20)


    # LEFT SIDE

    tk.Label(panel, text="Name", bg="#d9d9d9").place(x=50, y=80)
    name_entry = tk.Entry(panel, width=20)
    name_entry.place(x=50, y=105)


    tk.Label(panel, text="E-mail", bg="#d9d9d9").place(x=50, y=140)
    email_entry = tk.Entry(panel, width=20)
    email_entry.place(x=50, y=165)
    email_entry.insert(0, user_email)


    tk.Label(panel, text="Address", bg="#d9d9d9").place(x=50, y=200)
    address_entry = tk.Entry(panel, width=20)
    address_entry.place(x=50, y=225)


    tk.Label(panel, text="City", bg="#d9d9d9").place(x=50, y=260)
    city_entry = tk.Entry(panel, width=20)
    city_entry.place(x=50, y=285)


    # RIGHT SIDE

    tk.Label(panel, text="Number", bg="#d9d9d9").place(x=280, y=80)
    number_entry = tk.Entry(panel, width=20)
    number_entry.place(x=280, y=105)


    tk.Label(panel, text="Payment Method", bg="#d9d9d9").place(x=280, y=140)

    payment_var = tk.StringVar()
    payment_var.set("Cash")

    payment_dropdown = tk.OptionMenu(panel, payment_var, "Cash", "UPI")
    payment_dropdown.config(width=17)
    payment_dropdown.place(x=280, y=165)


    tk.Label(panel, text="State", bg="#d9d9d9").place(x=280, y=200)
    state_entry = tk.Entry(panel, width=20)
    state_entry.place(x=280, y=225)


    tk.Label(panel, text="Pin Code", bg="#d9d9d9").place(x=280, y=260)
    pin_entry = tk.Entry(panel, width=20)
    pin_entry.place(x=280, y=285)


    # ORDER FUNCTION

    def place_order():

        name = name_entry.get()
        email = email_entry.get()
        number = number_entry.get()
        address = address_entry.get()
        city = city_entry.get()
        state = state_entry.get()
        pin = pin_entry.get()
        payment = payment_var.get()


        if name == "" or email == "" or number == "" or address == "" or city == "" or state == "" or pin == "":

            messagebox.showerror("Error", "All fields required")
            return


        order = {

            "user": email,
            "name": name,
            "number": number,
            "address": address,
            "city": city,
            "state": state,
            "pin": pin,
            "payment": payment,
            "status": "Placed"
        }


        if os.path.exists(ORDER_FILE):

            with open(ORDER_FILE, "r") as f:
                try:
                    data = json.load(f)
                except:
                    data = []

        else:
            data = []


        data.append(order)


        with open(ORDER_FILE, "w") as f:
            json.dump(data, f, indent=4)


        messagebox.showinfo("Success", "Order Placed Successfully")


        checkout.destroy()
        success_screen(root)


    # ORDER BUTTON

    tk.Button(
        panel,
        text="Order Now",
        width=20,
        height=1,
        command=place_order
    ).place(x=170, y=340)
