import tkinter as tk


window = tk.Tk()
window.title("Franes&Background")
window.geometry("400x300")

my_frame = tk.Frame()
my_frame.pack(side = "left", fill = "both", expand = True)

label1 = tk.Label(my_frame , text = "Hello World", bg = "yellow")
label1.pack(side = "top", fill = 'both', expand = True)

# label1 = (side)It will fill the whole vertical space for the label1  but not for others
# label1 = (fill)It will not scatter over whole window
# label2 = (expand)It will expand over the window and grow according to window till the both other labels are matched
# label1 = (both) It will expand in both


label2 = tk.Label(window, text = "Hello Ashish", bg = "green")
label2.pack(side = "top", fill = 'both', expand = True)

label3 = tk.Label(window, text = "Hello Ankur",  bg = "red")
label3.pack(side = "top", fill = 'both', expand = True)

window.mainloop()