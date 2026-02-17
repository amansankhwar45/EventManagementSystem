import tkinter as tk
from tkinter import messagebox

from screens.cart import cart_screen
from screens.request_item import request_item_screen
from screens.order_status import order_status_screen
from screens.product_status import product_status_screen


def user_dashboard_screen(root, user_email):

    window = tk.Toplevel(root)
    window.title("User Dashboard")
    window.geometry("600x450")
    window.config(bg="#f0f0f0")

    panel = tk.Frame(window, bg="#d9d9d9", width=400, height=320)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(panel,
             text="User Dashboard",
             font=("Arial", 16, "bold"),
             bg="#d9d9d9").place(x=120, y=20)


    # CART BUTTON
    tk.Button(panel,
              text="Cart",
              width=20,
              height=2,
              command=lambda: cart_screen(root, user_email)
              ).place(x=120, y=70)


    # REQUEST ITEM BUTTON
    tk.Button(panel,
              text="Request Item",
              width=20,
              height=2,
              command=lambda: request_item_screen(root, user_email)
              ).place(x=120, y=120)


    # ORDER STATUS BUTTON
    tk.Button(panel,
              text="Order Status",
              width=20,
              height=2,
              command=lambda: order_status_screen(root, user_email)
              ).place(x=120, y=170)


    # PRODUCT STATUS BUTTON
    tk.Button(panel,
              text="Product Status",
              width=20,
              height=2,
              command=lambda: product_status_screen(root)
              ).place(x=120, y=220)


    # LOGOUT BUTTON
    tk.Button(panel,
              text="Logout",
              width=20,
              height=2,
              command=window.destroy
              ).place(x=120, y=270)
