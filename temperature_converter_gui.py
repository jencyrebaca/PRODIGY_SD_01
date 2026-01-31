import tkinter as tk
from tkinter import ttk, messagebox

def convert_temperature():
    try:
        temp = float(temp_entry.get())
        unit = unit_var.get()

        if unit == "Celsius":
            f = (temp * 9/5) + 32
            k = temp + 273.15
            result_label.config(
                text=f"Fahrenheit: {f:.2f} °F\nKelvin: {k:.2f} K"
            )

        elif unit == "Fahrenheit":
            c = (temp - 32) * 5/9
            k = c + 273.15
            result_label.config(
                text=f"Celsius: {c:.2f} °C\nKelvin: {k:.2f} K"
            )

        elif unit == "Kelvin":
            c = temp - 273.15
            f = (c * 9/5) + 32
            result_label.config(
                text=f"Celsius: {c:.2f} °C\nFahrenheit: {f:.2f} °F"
            )

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number")

# GUI Window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("450x400")
root.resizable(False, False)

# Heading
tk.Label(root, text="Temperature Converter", font=("Times new roman", 20, "bold")).pack(pady=5)

# Input field
tk.Label(root, text="Enter Temperature:").pack()
temp_entry = tk.Entry(root)
temp_entry.pack(pady=5)

# Unit selection
tk.Label(root, text="Select Unit:").pack()
unit_var = tk.StringVar(value="Celsius")

unit_menu = ttk.Combobox(
    root,
    textvariable=unit_var,
    values=["Celsius", "Fahrenheit", "Kelvin"],
    state="readonly"
)
unit_menu.pack(pady=5)

# Convert button
tk.Button(root, text="Convert", command=convert_temperature).pack(pady=10)

# Result display
result_label = tk.Label(root, text="", font=("Times new roman", 16))
result_label.pack(pady=10)

# Run app
root.mainloop()
