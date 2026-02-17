import tkinter as tk

# IMPORT ALL SCREENS
from screens.maintain_membership import maintain_membership_screen
from screens.maintain_user import maintain_user_screen
from screens.maintain_vendor import maintain_vendor_screen


def admin_dashboard_screen(root):

    dashboard = tk.Toplevel(root)
    dashboard.title("Admin Dashboard")
    dashboard.geometry("700x500")
    dashboard.configure(bg="#f0f0f0")


    # ===== MAIN PANEL =====
    panel = tk.Frame(
        dashboard,
        bg="#d0d0d0",
        bd=2,
        relief="ridge"
    )

    panel.place(
        relx=0.5,
        rely=0.5,
        anchor="center",
        width=550,
        height=320
    )


    # ===== BUTTON STYLE =====
    left_btn = {
        "width": 18,
        "height": 1,
        "font": ("Arial", 11),
        "bg": "white",
        "bd": 2
    }

    right_btn = {
        "width": 10,
        "height": 1,
        "font": ("Arial", 10),
        "bg": "white",
        "bd": 2
    }


    # ===== GRID SETTINGS =====
    panel.columnconfigure(0, weight=1)
    panel.columnconfigure(1, weight=1)
    panel.columnconfigure(2, weight=1)


    # ===== ROW 0 =====
    tk.Button(
        panel,
        text="Home",
        **left_btn
    ).grid(
        row=0,
        column=0,
        padx=20,
        pady=20
    )


    tk.Button(
        panel,
        text="Logout",
        **left_btn,
        command=dashboard.destroy
    ).grid(
        row=0,
        column=2,
        padx=20,
        pady=20
    )


    # ===== ROW 1 MEMBERSHIP =====
    tk.Button(
        panel,
        text="Membership",
        **left_btn
    ).grid(
        row=1,
        column=0,
        padx=20,
        pady=15
    )


    tk.Button(
        panel,
        text="Add",
        **right_btn,
        command=lambda: maintain_membership_screen(root)
    ).grid(
        row=1,
        column=1,
        padx=5
    )


    tk.Button(
        panel,
        text="Update",
        **right_btn,
        command=lambda: maintain_membership_screen(root)
    ).grid(
        row=1,
        column=2,
        padx=5
    )


    # ===== ROW 2 USER MANAGEMENT =====
    tk.Button(
        panel,
        text="User Management",
        **left_btn
    ).grid(
        row=2,
        column=0,
        padx=20,
        pady=15
    )


    tk.Button(
        panel,
        text="Add",
        **right_btn,
        command=lambda: maintain_user_screen(root)
    ).grid(
        row=2,
        column=1,
        padx=5
    )


    tk.Button(
        panel,
        text="Update",
        **right_btn,
        command=lambda: maintain_user_screen(root)
    ).grid(
        row=2,
        column=2,
        padx=5
    )


    # ===== ROW 3 VENDOR MANAGEMENT =====
    tk.Button(
        panel,
        text="Vendor Management",
        **left_btn
    ).grid(
        row=3,
        column=0,
        padx=20,
        pady=15
    )


    tk.Button(
        panel,
        text="Add",
        **right_btn,
        command=lambda: maintain_vendor_screen(root)
    ).grid(
        row=3,
        column=1,
        padx=5
    )


    tk.Button(
        panel,
        text="Update",
        **right_btn,
        command=lambda: maintain_vendor_screen(root)
    ).grid(
        row=3,
        column=2,
        padx=5
    )
