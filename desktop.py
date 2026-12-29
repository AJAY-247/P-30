"""Project 01: Desktop calculator using Tkinter."""
import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        root.title("P-30 | Calculator")
        root.geometry("320x420")
        root.resizable(False, False)
        self.expression = tk.StringVar()
        tk.Entry(root, textvariable=self.expression, font=("Segoe UI", 22), justify="right").pack(fill="x", padx=14, pady=18, ipady=12)
        for line in (("7", "8", "9", "/"), ("4", "5", "6", "*"), ("1", "2", "3", "-"), ("C", "0", ".", "+")):
            row = tk.Frame(root)
            row.pack(expand=True, fill="both", padx=10)
            for label in line:
                tk.Button(row, text=label, font=("Segoe UI", 16), command=lambda value=label: self.press(value)).pack(side="left", expand=True, fill="both", padx=3, pady=3)
        tk.Button(root, text="=", font=("Segoe UI", 18, "bold"), command=self.solve).pack(fill="both", padx=13, pady=10, ipady=8)

    def press(self, value):
        self.expression.set("" if value == "C" else self.expression.get() + value)

    def solve(self):
        expression = self.expression.get()
        if not expression or any(char not in "0123456789.+-*/() " for char in expression):
            messagebox.showerror("Invalid input", "Enter a valid arithmetic expression.")
            return
        try:
            self.expression.set(str(eval(expression, {"__builtins__": {}}, {})))
        except ZeroDivisionError:
            messagebox.showerror("Math error", "Cannot divide by zero.")
        except (SyntaxError, TypeError, ValueError):
            messagebox.showerror("Invalid input", "Check the expression and try again.")

if __name__ == "__main__":
    window = tk.Tk()
    CalculatorApp(window)
    window.mainloop()
