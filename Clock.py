from tkinter import *
import time


root = Tk()
root.title("Clock")
root.geometry("900x600")

def clock():
    hour = time.strftime("%H")
    minute = time.strftime("%M")
    second = time.strftime("%S")
    day = time.strftime("%A")
    zoneB = time.strftime("%Z")
    month = time.strftime("%B")
    am_pm = time.strftime("%p")

    my_label.config(text=hour + ":" + minute + ":" + second + " " + am_pm)
    my_label.after(1000, clock)

    my_label2.config(text=day + "," + " " + month)
    my_label2.after(1000, clock)

    my_label3.config(text=zoneB)
    my_label3.after(1000, clock)

def update():
    my_label.config(text="")

my_label = Label(root, text="", font=("Helvetica", 48), fg="green", bg="black")
my_label.pack(pady=20)

my_label2 = Label(root, text="", font=("Helvetica", 48), fg="green", bg="black")
my_label2.pack(pady=20)

my_label3 = Label(root, text="", font=("Helvetica", 48), fg="green", bg="black")
my_label3.pack(pady=20)

clock()

my_label.after(1000, update)

root.mainloop()