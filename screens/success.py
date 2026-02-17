import tkinter as tk


def success_screen(root):

    window = tk.Toplevel(root)
    window.title("Success")
    window.geometry("500x350")
    window.configure(bg="#f0f0f0")


    panel = tk.Frame(window, bg="#d9d9d9", width=350, height=200)
    panel.place(relx=0.5, rely=0.5, anchor="center")


    tk.Label(
        panel,
        text="Order Placed Successfully",
        font=("Arial", 16, "bold"),
        fg="green",
        bg="#d9d9d9"
    ).place(x=50, y=60)


    def close_window():

        window.destroy()


    tk.Button(
        panel,
        text="Back to Dashboard",
        width=18,
        command=close_window
    ).place(x=100, y=120)
