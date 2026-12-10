
import tkinter as tk
from tkinter import messagebox
import json
import urllib.request
import urllib.error

# Flask API address
API_URL = "http://127.0.0.1:5000/submit"

# Create the GUI window
root = tk.Tk()
root.title("Purchase Information Form")
root.geometry("460x500")
root.configure(bg="#FCE4F3")

# Variables for purchase information
product_id_var = tk.StringVar()
description_var = tk.StringVar()
name_var = tk.StringVar()
email_var = tk.StringVar()
price_var = tk.StringVar()
online_var = tk.BooleanVar(value=False)


# Validate the information entered
def validate():
    if not product_id_var.get().strip():
        return "Product ID cannot be empty."

    if not description_var.get().strip():
        return "Description cannot be empty."

    if not name_var.get().strip():
        return "Name cannot be empty."

    email = email_var.get().strip()
    if not email or "@" not in email:
        return "Enter a valid email address."

    try:
        price = float(price_var.get().strip())
    except ValueError:
        return "Enter a valid numerical price."

    if not 0 <= price <= 1000:
        return "Price must be between $0.00 and $1,000.00."

    return None


# Collect the information as a dictionary
def collect_data():
    return {
        "product_id": product_id_var.get().strip(),
        "description": description_var.get().strip(),
        "name": name_var.get().strip(),
        "email": email_var.get().strip(),
        "price": float(price_var.get().strip()),
        "online": online_var.get()
    }


# Send purchase information to Flask
def submit_form():
    error = validate()

    if error:
        messagebox.showerror("Validation Error", error)
        return

    data = collect_data()
    payload = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            result = json.loads(response.read().decode("utf-8"))

        messagebox.showinfo(
            "Purchase Submitted",
            f"Server replied:\n{result}"
        )

    except urllib.error.HTTPError as error:
        messagebox.showerror(
            "Server Error",
            f"HTTP error: {error.code}"
        )

    except Exception as error:
        messagebox.showerror(
            "Connection Error",
            str(error)
        )


# Helper function for form labels and entry boxes
def add_field(label_text, variable):
    tk.Label(
        root,
        text=label_text,
        bg="#FCE4F3",
        fg="#753A73",
        font=("Arial", 11, "bold")
    ).pack(pady=(9, 2))

    tk.Entry(
        root,
        textvariable=variable,
        width=35
    ).pack()


# Create the purchase form
tk.Label(
    root,
    text="Purchase Information",
    font=("Arial", 18, "bold"),
    bg="#FCE4F3",
    fg="#753A73"
).pack(pady=15)

add_field("Product ID", product_id_var)
add_field("Description", description_var)
add_field("Customer Name", name_var)
add_field("Email Address", email_var)
add_field("Price ($)", price_var)

tk.Checkbutton(
    root,
    text="Online Purchase (unchecked = In-Store)",
    variable=online_var,
    bg="#FCE4F3",
    fg="#753A73",
    activebackground="#FCE4F3"
).pack(pady=15)

tk.Button(
    root,
    text="Submit Purchase",
    command=submit_form,
    bg="#DDA0DD",
    fg="black",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=5
).pack(pady=10)

root.mainloop()
