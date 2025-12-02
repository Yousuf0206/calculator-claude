import tkinter as tk
from calculator import Calculator

class CalculatorUI:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")

        self.calculator = Calculator()

        self.display = tk.Entry(master, width=30, borderwidth=5)
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        self.create_buttons()

    def create_buttons(self):
        # Define button layout
        button_texts = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", "C", "=", "+"
        ]

        row = 1
        col = 0
        for text in button_texts:
            button = tk.Button(self.master, text=text, padx=20, pady=10, command=lambda t=text: self.button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 3:
                col = 0
                row += 1

    def button_click(self, text):
        if text == "C":
            self.display.delete(0, tk.END)
            self.calculator.clear()
        elif text == "=":
            try:
                result = self.calculator.evaluate(self.display.get())
                self.display.delete(0, tk.END)
                self.display.insert(0, str(result))
            except Exception as e:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
        else:
            current_text = self.display.get()
            self.display.delete(0, tk.END)
            self.display.insert(0, current_text + text)


if __name__ == "__main__":
    root = tk.Tk()
    my_gui = CalculatorUI(root)
    root.mainloop()
