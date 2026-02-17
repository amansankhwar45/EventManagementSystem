import tkinter as tk
from tkinter import messagebox

from screens.vendor_requests import vendor_requests_screen
from screens.add_item import add_item_screen
from screens.product_status import product_status_screen


def vendor_dashboard_screen(root, vendor_email):

    window = tk.Toplevel(root)
    window.title("Vendor Dashboard")
    window.geometry("600x450")
    window.config(bg="#f0f0f0")

    panel = tk.Frame(window, bg="#d9d9d9", width=400, height=320)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(panel,
             text="Vendor Dashboard",
             font=("Arial", 16, "bold"),
             bg="#d9d9d9").place(x=110, y=20)


    # VIEW REQUESTS
    tk.Button(panel,
              text="View Item Requests",
              width=22,
              height=2,
              command=lambda: vendor_requests_screen(root)
              ).place(x=110, y=70)


    # ADD PRODUCT
    tk.Button(panel,
              text="Add Product",
              width=22,
              height=2,
              command=lambda: add_item_screen(root, vendor_email)
              ).place(x=110, y=130)


    # PRODUCT STATUS
    tk.Button(panel,
              text="Product Status",
              width=22,
              height=2,
              command=lambda: product_status_screen(root)
              ).place(x=110, y=190)


    # LOGOUT
    tk.Button(panel,
              text="Logout",
              width=22,
              height=2,
              command=window.destroy
              ).place(x=110, y=250)
