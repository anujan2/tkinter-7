import tkinter as tk
from tkinter import *
from tkinter import messagebox

def calculate():
    try:
        amount = int(entry_amount.get())
        denominations = [100,50,20,10,5]
        result_text = ""

        if amount <= 0:
            messagebox.showerror("Please enter a positive amount.")
            return

        for i in denominations:
            count = amount // i
            if count > 0:
                result_text += f" {i} x {count} = {i * count} \n"
            amount %= i

        result_label.config(text=result_text)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

# Main window setup
root = Tk()
root.title("Denomination Calculator")
root.configure(bg="skyblue")
root.geometry("500x500")

# Entry label
label = Label(root, text="Enter Amount:")
label.pack()
# Entry widget
entry_amount = Entry(root, width=20)
entry_amount.pack()

# Calculate button
btn = Button(root, text="Calculate", command=calculate)
btn.pack()

# Result label
result_label = tk.Label(root, text=" ",bg="yellow", font=("Helvetica", 20))
result_label.pack()

# Run the application
root.mainloop()
