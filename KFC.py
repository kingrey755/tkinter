from tkinter import *
from tkinter import messagebox
import time




home = Tk()
home.title("My KFC")
home.geometry("500x500")

logo = "\u6463"
food = "\u1347"



# Define order()
def order():
    gui = Tk()
    gui.title("Menu")
    gui.geometry("600x700")
    

    my_label72 = Label(gui, text="Only 5 items are allowed to be ordered at a time", font=("Freestyle Script", 20), fg="red")
    my_label72.pack()
    def add():
        food_list.insert(END, food_items.get())
        food_items.delete(0, END)

    def delete():
        food_list.delete(ANCHOR)

    def clock():
       messagebox.showinfo("", "Here is your food\nEnjoy!")
       



    def done():
        end = Tk()
        end.title("     ")
        end.geometry("400x300")
    

        my_label3 = Label(end, text=logo, font=("Helvetica", 100), fg="red")
        my_label3.pack() 

        my_label33 = Label(end, text="Your food will be served very quickly")
        my_label33.pack()

        my_label36 = Label(end, text="")

        my_label36.config(text="")
        my_label36.after(5000, clock)

        end.mainloop()
    

        


        




    my_label2 = Label(gui, text=logo, font=("Helvetica", 100), fg="red")
    my_label2.pack()

    food_list = Listbox(gui, font=("Helvetica", 30), bd=0, width=25, height=5, bg="SystemButtonFace", fg="#464646", highlightthickness=0, selectbackground="#a6a6a6", activestyle="none")
    food_list.pack(pady=10)

    food_items = Entry(gui, font=("Helvetica", 23))
    food_items.pack(pady=27)

    add_button = Button(gui, text="Add Item", font=("Helvetica", 20), command=add)
    add_button.pack(padx=20)

    delete_button = Button(gui, text="Delete Item", command=delete)
    delete_button.pack(padx=30)

    done_button = Button(gui, text="Done!", command=done)
    done_button.pack()


    gui.mainloop()


# Make the logo
my_label = Label(home, text=logo, font=("Helvetica", 100), fg="red")
my_label.pack()

# Define the welcome label
home_label = Label(home, text="My KFC", font=("Freestyle Script", 45), fg="red")
home_label.pack(pady=20)

# Add the order button
order_button = Button(home, text="Order now!", font=("Freestyle Script", 15), fg="red", command=order)
order_button.pack(pady=30)

home.mainloop()