from tkinter import *
import tkinter as tk
from tkinter import ttk
import ctypes

root = Tk()
root.title("SimpleCalc")
root.geometry("400x600")
root.resizable(False, False)

#Disign for Battons
BTN_FONT = ("Arial", 18)
BTH_WIDTH = 5
BTN_HEIGHT = 2

# Alignment
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_columnconfigure(3, weight=1)
root.grid_columnconfigure(4, weight=1)
root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)
root.grid_rowconfigure(2, weight=1)
root.grid_rowconfigure(3, weight=1)
root.grid_rowconfigure(4, weight=1)

# Buttons raised
btn_clear = tk.Button(root, text="Clear", relief="raised", font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: status_display.delete(0, tk.END))
btn_backspace = tk.Button(root, text="⌫", relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT,  command=lambda: backspace())
btn_percent = tk.Button(root, text="%",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: percent())
btn_one = tk.Button(root, text="1",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("1"))
btn_two = tk.Button(root, text="2",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("2"))
btn_three = tk.Button(root, text="3",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("3"))
btn_four = tk.Button(root, text="4",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("4"))
btn_five = tk.Button(root, text="5",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("5"))
btn_six = tk.Button(root, text="6",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("6"))
btn_seven = tk.Button(root, text="7",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("7"))
btn_eight = tk.Button(root, text="8",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("8"))
btn_nine = tk.Button(root, text="9",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("9"))
btn_zero = tk.Button(root, text="0",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("0"))
btn_dot = tk.Button(root, text=".",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("."))
btn_divide = tk.Button(root, text="/",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("/"))
btn_multiply = tk.Button(root, text="*",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("*"))
btn_sum = tk.Button(root, text="+",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("+"))
btn_subtract = tk.Button(root, text="-",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: add_symbol("-"))
btn_equal = tk.Button(root, text="=",relief="raised",font=BTN_FONT,width=BTH_WIDTH, height=BTN_HEIGHT, command=lambda: calculate())


# numbers and control
btn_clear.grid(row=1, column=0, padx=10, pady=10)
btn_backspace.grid(row=1, column=1, padx=10, pady=10)
btn_percent.grid(row=1, column=2, padx=10, pady=10)
btn_one.grid(row=2, column=0, padx=10, pady=10)
btn_two.grid(row=2, column=1, padx=10, pady=10)
btn_three.grid(row=2, column=2, padx=10, pady=10)
btn_four.grid(row=3, column=0, padx=10, pady=10)
btn_five.grid(row=3, column=1, padx=10, pady=10)
btn_six.grid(row=3, column=2, padx=10, pady=10)
btn_seven.grid(row=4, column=0, padx=10, pady=10)
btn_eight.grid(row=4, column=1, padx=10, pady=10)
btn_nine.grid(row=4, column=2, padx=10, pady=10)
btn_zero.grid(row=5, column=1, padx=10, pady=10)
btn_dot.grid(row=5, column=2, padx=10, pady=10)

# Operations
btn_divide.grid(row=1, column=3, padx=10, pady=10)
btn_multiply.grid(row=2, column=3, padx=10, pady=10)
btn_sum.grid(row=3, column=3, padx=10, pady=10)
btn_subtract.grid(row=4, column=3, padx=10, pady=10)
btn_equal.grid(row=5, column=3, padx=10, pady=10)

# Check
def validate_calc_inpiut(P):
    allowed_chars = "0123456789+-/*."

    if P == "":
        return True

    if all(char in allowed_chars for char in P):
        return True

    return False

check_symbols = (root.register(validate_calc_inpiut), "%P")

# Display
status_display = tk.Entry(
    root,
    validate="key",
    validatecommand=check_symbols,
    font=("Arial", 24),
    justify="right",
    bd=0,
    relief="flat",
    highlightthickness=0
    )

# Place Display
status_display.grid(row=0, column=0, columnspan=4, padx=10, pady=15, sticky="ew")

# Add symbols on display
def add_symbol(symbol):
    current_symbols = status_display.get()
    new_symbol = current_symbols + symbol
    status_display.delete(0, tk.END)
    status_display.insert(0, new_symbol)

# Erase last symbol
def backspace():
    current_symbols = status_display.get()
    new_symbol = current_symbols[:-1]
    status_display.delete(0, tk.END)
    status_display.insert(0, new_symbol)

def percent():
    current_symbols = status_display.get()
    if current_symbols == "":
        return

    try:
        value = eval(current_symbols)
        percent_value = value * 0.01

        if percent_value.is_integer():
            percent_value = int(percent_value)

        status_display.delete(0, tk.END)
        status_display.insert(0, str(percent_value))

    except Exception:
        status_display.delete(0, tk.END)
        status_display.insert(0, "Error")


# Main function
def calculate():
    expression = status_display.get()

    try:
        result = eval(expression)
        status_display.delete(0, tk.END)
        status_display.insert(0, str(result))

    except:
        status_display.delete(0, tk.END)
        status_display.insert(0, "Error")
root.mainloop()