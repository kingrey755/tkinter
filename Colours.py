from re import M
from tkinter import *
from tkinter import colorchooser


root = Tk()
root.title("Colour Picker")
root.geometry("400x400")

def colour():
    my_colour = colorchooser.askcolor()[0]
    my_label = Label(root, text=my_colour).pack(pady=10)
    my_label2 = Label(root, text="You picked a colour!", font=("Helvetica", 32)).pack()

my_button = Button(root, text="Pick a colour", command=colour).pack()


root.mainloop()