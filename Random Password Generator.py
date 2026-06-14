from tkinter import *
from random import randint

root = Tk()
root.title("Password Generator")
root.geometry("500x350")

my_password = chr(randint(33,126))


def new_rand():
    pw_entry.delete(0, END)

    pw_length = int(my_entry.get())

    my_password = ""

    for x in range(pw_length):
        my_password += chr(randint(33,126))

    pw_entry.insert(0, my_password)



lf = LabelFrame(root, text="How many characters would you like?")
lf.pack(pady=20)

my_entry = Entry(lf, font=("Helvetica", 24))
my_entry.pack(pady=20, padx=20)

pw_entry = Entry(root, text="", font=("Helvetica", 24), bd=0, bg="systembuttonface")
pw_entry.pack(pady=20)

my_frame = Frame(root)
my_frame.pack(pady=20)

my_button = Button(root, text="Generate your own password", command=new_rand)
my_button.pack(pady=20)






root.mainloop()