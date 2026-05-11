import tkinter as tk
import tkinter.font as tfont
from tkinter import Entry
from tkinter import ttk

window = tk.Tk()
window.title("My ttk window")
window.geometry("300x300")

custom_font = tfont.Font(family = "Times New Roman", size = 20, weight = "bold")
label = tk.Label(text = "Click the button", font = custom_font)
label.pack()

# Defining the function for the button
def func_btn() :
    input_text = user_input.get()
    label.config(text = input_text)

# Entry()
user_input = ttk.Entry()    # Default
user_input.pack()
user_input.get()


# Button
button = ttk.Button(text = "Click me", command = func_btn)
button.pack()




window.mainloop()