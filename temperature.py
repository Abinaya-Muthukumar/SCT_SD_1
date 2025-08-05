import tkinter as tk
from tkinter import ttk, messagebox

def convert_temperature():
    try:
        value = float(entry_temp.get())
        from_unit = combo_from.get()
        to_unit = combo_to.get()

        if from_unit == to_unit:
            result = value
        elif from_unit == "Celsius":
            if to_unit == "Fahrenheit":
                result = (value * 9/5) + 32
            elif to_unit == "Kelvin":
                result = value + 273.15
        elif from_unit == "Fahrenheit":
            if to_unit == "Celsius":
                result = (value - 32) * 5/9
            elif to_unit == "Kelvin":
                result = (value - 32) * 5/9 + 273.15
        elif from_unit == "Kelvin":
            if to_unit == "Celsius":
                result = value - 273.15
            elif to_unit == "Fahrenheit":
                result = (value - 273.15) * 9/5 + 32

        label_result.config(text=f"Result: {result:.2f} {to_unit}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# GUI Setup
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x250")
root.resizable(False, False)

# Input
tk.Label(root, text="Enter Temperature:", font=("Arial", 12)).pack(pady=10)
entry_temp = tk.Entry(root, font=("Arial", 12), justify='center')
entry_temp.pack()

# From and To Unit
tk.Label(root, text="Convert From:", font=("Arial", 10)).pack(pady=5)
combo_from = ttk.Combobox(root, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_from.pack()

tk.Label(root, text="Convert To:", font=("Arial", 10)).pack(pady=5)
combo_to = ttk.Combobox(root, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_to.pack()

# Convert Button
tk.Button(root, text="Convert", command=convert_temperature, bg="skyblue", font=("Arial", 12)).pack(pady=15)

# Result
label_result = tk.Label(root, text="Result: ", font=("Arial", 12, "bold"))
label_result.pack()

root.mainloop()
