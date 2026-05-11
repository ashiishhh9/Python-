import tkinter as tk
import tkinter.font as tfont
from Tkinter.Another import custom_font

window = tk.Tk()
window.title("Text, Seperator and Padding")
window.geometry("500x500")

label = tk.Label(window, text = "Click Here")
label.pack()



window.mainloop()