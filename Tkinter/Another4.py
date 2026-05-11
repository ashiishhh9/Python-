# Text , Seperator and padding

import tkinter as tk
import tkinter.font as tfont
from tkinter import Entry
from tkinter import ttk

window = tk.Tk()
window.title("My new app")
window.geometry("500x500")
# window.destroy()

## ***************************************************************************************************************************************** ##
# Label
custom_font = tfont.Font(family = "Times New Roman", size = 20, weight = "bold")
label = ttk.Label(text = "Click the button", font = custom_font, padding = 20)  # This will create padding
label.pack()

# Now we will provide padding between text box and quit button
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
button.pack()   # button.pack(pady = 10

quit_button = ttk.Button(text = "Quit", command = window.destroy)
quit_button.pack(pady = 10)

# If we wanto to provide to provide the padding between text box and seperator
## ******************************************************************************************************************************************************** ##
# Seperator

sep = ttk.Separator(orient = "horizontal")
sep.pack(fill = "x")  # x axis

# This will create the seperator between the quit button and text area
# By default it is 1 px we have to use fill arguement to utilize full space
## ******************************************************************************************************************************************************** ##

# Text box creation
text = tk.Text(height = 5, width = 25)  # It will create the fix area
text.pack(pady = 5)
text.focus()  # ensures to go cursor inside

# Suggestive comments
text.insert("1.0", "Enter your comments")   # 1 , 0 : in first line zeroth characters  # It will be displayed

# Enable/disable the text box
# text["state"] = "disabled"   # This will disable the text box to open this set disabled --> normal

#  Functon for enable the text button
# def enable_btn():
#     text["state"]  = "normal"

#  Enable button to enable the disabled text area
# enable_btn = ttk.Button(text = "Enable", command = enable_btn)
# enable_btn.pack()

# text_data = text.get("1.0", "end")
# print(text_data)  // we have written this in function

output_label = tk.Label(text="")  # For printing in the window
output_label.pack()

def text_functon() :
    text_data = text.get("1.0", "end")
    # print(text_data)  // This will print in the terminsal
    output_label.config(text=text_data)

# This button will get the data in the terminal what we have written in the text box
text_btn = ttk.Button(text = "Click me", command = text_functon)
text_btn.pack()

## ******************************************************************************************************************************************************** ##
"""
Padding : 
Padding is used to set the equeal space between the buttons or text area
we can use it by : padx = 10...or something and pady = 10 in the pack()
padx = x axis
pady = y axis
"""



## ******************************************************************************************************************************************************** ##

window.mainloop()


""" 
How to create the text box
How to fix it's height and width
How to insert teh cursor inside the text box
How to write comment in the text box to what to write here
Disabling the text box using --> state {disabled, enabled
"""