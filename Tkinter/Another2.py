# Button and change label text and showing the data in the window and terminal

import tkinter as tk
import tkinter.font as tfont

window = tk.Tk()
window.title("My window")
window.minsize(width=300, height=300)

custom_font = tfont.Font(family = "Times New Roman", size = 20, weight = "bold")

label = tk.Label(text = "Hello World", font = custom_font)
label.pack()

# Change the label
# label["text"] = "Have a nice day!"
# label.config(text = "Hey that's the config")

# Defining the function for the button
count = 0
def func_btn() :
    global count
    count = count + 1
    # print("Button pressed")   # It will be printed in terminal
    label.config(text = f"Button got clicked {count} time")   # After clicking the button it will come

# Button
button = tk.Button(text = "Click me", command = func_btn)
button.pack()
window.mainloop()

