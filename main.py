import tkinter as tk

from screens.admin_signup import admin_signup_screen
from screens.admin_login import admin_login_screen
from screens.vendor_login import vendor_login_screen
from screens.user_login import user_login_screen
from screens.user_signup import user_signup_screen


def main_screen():

    root = tk.Tk()

    root.title("Event Management System")

    root.geometry("600x500")

    root.configure(bg="#f0f0f0")

    panel = tk.Frame(root, bg="#d9d9d9", width=400, height=350)

    panel.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        panel,
        text="Event Management System",
        font=("Arial", 18, "bold"),
        bg="#d9d9d9"
    ).place(x=60, y=30)

    # ADMIN SIGNUP
    tk.Button(
        panel,
        text="Admin Signup",
        width=20,
        command=lambda: admin_signup_screen(root)
    ).place(x=120, y=100)

    # ADMIN LOGIN
    tk.Button(
        panel,
        text="Admin Login",
        width=20,
        command=lambda: admin_login_screen(root)
    ).place(x=120, y=140)

    # VENDOR LOGIN
    tk.Button(
        panel,
        text="Vendor Login",
        width=20,
        command=lambda: vendor_login_screen(root)
    ).place(x=120, y=180)

    # USER LOGIN
    tk.Button(
        panel,
        text="User Login",
        width=20,
        command=lambda: user_login_screen(root)
    ).place(x=120, y=220)

    # ✅ USER SIGNUP (NEW BUTTON)
    tk.Button(
        panel,
        text="User Signup",
        width=20,
        command=lambda: user_signup_screen(root)
    ).place(x=120, y=260)

    root.mainloop()


if __name__ == "__main__":
    main_screen()
