# Step 1 : Importing
from tkinter import *


# Step 2 : GUI Interaction
window = Tk()
window.geometry("500x500")

# Step 3 : Adding Input

# Entry box
entry = Entry(window, width=56, borderwidth=5)
# entry.place (x=0, y=0)
entry.pack(side="top")

# Buttons
def click(num):
    result = entry.get()
    entry.insert(END, str(num))

#*****************************************************#
"""Alternate Way ===>>                                #                             
def click(num):                                       #         
    result = entry.get()                              #      
    entry.delete(0, END)                              # 
    entry.insert(0, result + str(num))                #
                                                      #
"""                                                   #
#*****************************************************#

btn = Button(window, text="1", width="12", command = lambda: click(1))
btn.place(x=10, y=40)

btn = Button(window, text="2", width="12", command = lambda: click(2))
btn.place(x=100, y=40)

btn = Button(window, text="3", width="12", command = lambda: click(3))
btn.place(x=190, y=40)

# Operators
#******************************************************************#
def add():
    global i, math
    i = int(entry.get())
    math = "addition"
    entry.delete(0, END)               #
                                                                   #
btn = Button(window, text="+", width="12", command = add)          #
btn.place(x=280, y=40)                                             #
#*******************************************************************#


#*******************************************************************#
def sub():
    global i, math
    i = int(entry.get())
    math = "subtraction"
    entry.delete(0, END)
btn = Button(window, text="-", width="12", command = sub)
btn.place(x=370, y=40)
#*******************************************************************#

btn = Button(window, text="4", width="12", command = lambda: click(4))
btn.place(x=10, y=80)

btn = Button(window, text="5", width="12", command = lambda: click(5))
btn.place(x=100, y=80)

btn = Button(window, text="6", width="12", command = lambda: click(6))
btn.place(x=190, y=80)

#*******************************************************************#
def mul():
    global i, math
    i = int(entry.get())
    math = "multiplication"
    entry.delete(0, END)
btn = Button(window, text="x", width="12", command = mul)
btn.place(x=280, y=80)
#*******************************************************************#

#*******************************************************************#

def div():
    global i, math
    i = int(entry.get())
    math = "division"
    entry.delete(0, END)
btn = Button(window, text="/", width="12", command = div)
btn.place(x=370, y=80)
#*******************************************************************#


btn = Button(window, text="7", width="12", command = lambda: click(7))
btn.place(x=10, y=120)

btn = Button(window, text="8", width="12", command = lambda: click(8))
btn.place(x=100, y=120)

btn = Button(window, text="9", width="12", command = lambda: click(9))
btn.place(x=190, y=120)

btn = Button(window, text="0", width="12", command = lambda: click(0))
btn.place(x=280, y=120)


def equal() :
    n2 = entry.get()
    entry.delete(0, END)
    if math == "addition" :
        entry.insert(0, i + int(n2))
    elif math == "subtraction" :
        entry.insert(0, i - int(n2))
    elif math == "multiplication" :
        entry.insert(0, i * int(n2))
    elif math == "division" :
        entry.insert(0, i / int(n2))

btn = Button(window, text="=", width="12", command = equal)
btn.place(x=280, y=120)


def clear() :
    entry.delete(0, END)
    entry.insert(0, "")

btn = Button(window, text="Clear", width="12", bg = 'red', command=clear)
btn.place(x=10, y=160)

# mainloop
mainloop()