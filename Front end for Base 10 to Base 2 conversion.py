import tkinter as tk
from tkinter import messagebox


def decimal_to_binary():
    try:
        decimal_num = int(input_box.get())
        result = bin(decimal_num)[2:]
        result_label.config(text=f"Binary: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid decimal number.")


def binary_to_decimal():
    try:
        binary_num = input_box.get()

        # Validate binary input
        if not all(bit in "01" for bit in binary_num):
            raise ValueError

        result = int(binary_num, 2)
        result_label.config(text=f"Decimal: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid binary number.")


# Create window
root = tk.Tk()
root.title("Base Converter")
root.geometry("450x280")
root.resizable(False, False)

# Heading
title_label = tk.Label(
    root,
    text="Base 10 ↔ Base 2 Converter",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=10)

# Input field
input_box = tk.Entry(root, font=("Arial", 14), width=25)
input_box.pack(pady=10)

# Buttons
decimal_button = tk.Button(
    root,
    text="Decimal ➜ Binary",
    font=("Arial", 12),
    command=decimal_to_binary
)
decimal_button.pack(pady=5)

binary_button = tk.Button(
    root,
    text="Binary ➜ Decimal",
    font=("Arial", 12),
    command=binary_to_decimal
)
binary_button.pack(pady=5)

# Result label
result_label = tk.Label(
    root,
    text="Enter a number above and select the desired option",
    font=("Arial", 12),
    fg="blue"
)
result_label.pack(pady=20)

# Exit program
exit_button = tk.Button(
    root,
    text="Exit",
    font=("Arial", 14, "bold"),
    fg="red",
    command=root.destroy
)
exit_button.pack(pady=5)
# Run application
root.mainloop()
