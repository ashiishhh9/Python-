import tkinter as tk


window = tk.Tk()
window.title("Tkinter Introduction")

# LABEL
# label = tk.Label(text = "This is the label")  # In this case window will become smaller

# Changing the font
# label = tk.Label(text = "This is the label", font = ("Arial", 12 , "bold"))

# Changing the font using variable
# 1. define variable
custom_font = ("Arial", 20, "bold")
# 2. Then use it
label = tk.Label(text = "Hey Hello World", font = custom_font)

# Allignment of the string where we want to print
# label.pack(side = "top")
# label.pack(side = "bottom")
# label.pack(side = "left")
# label.pack(side = "right")
label.pack(expand = True, fill = "both")
 

window.minsize(width=300, height=300)   # It will create this size window
label.pack()
# label.config(font=custom_font) # we can declare our font here also


window.mainloop()

