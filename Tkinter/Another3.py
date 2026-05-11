import tkinter as tk
import tkinter.font as tfont

window = tk.Tk()
window.title("My window")
window.minsize(width=300, height=300)

custom_font = tfont.Font(family = "Times New Roman", size = 20, weight = "bold")
label = tk.Label(text = "Click the button", font = custom_font)
label.pack()

# Defining the function for the button
def func_btn() :
    input_text = user_input.get()
    label.config(text = input_text)   # After clicking the button it will come

# Entry()
user_input = tk.Entry()    # Default
# user_input = tk.Entry(width = 30, show = "*")   # It will show the stars while typing in that box
user_input.pack()
user_input.get()


# Button
button = tk.Button(text = "Click me", command = func_btn)
button.pack()




window.mainloop()