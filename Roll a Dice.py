from tkinter import *
import random

root = Tk()
root.title("Dice Roller")
root.geometry("500x500")

# Get the dice number
def get_number(x):
    if x == "\u2680":
        return(1)
    elif x == "\u2681":
        return(2)
    elif x == "\u2682":
        return(3)
    elif x == "\u2683":
        return(4)
    elif x == "\u2684":
        return(5)
    else:
        return(6)

# Roll the Dice
def roll_dice():
    #Roll Random Dice
    d1 = random.choice(my_dice)
    

    # Dice numbers
    sd1 = get_number(d1)
    


    # Update labels
    dice_label1.config(text=d1)
  

    # Update sub Labels
    sub_dice_label1.config(text=sd1)
   
    



# Create a Dice list
my_dice = ["\u2680", "\u2681", "\u2682", "\u2683", "\u2684", "\u2685"]


# Create a Frame
my_frame = Frame(root)
my_frame.pack(pady=20)

# Create Dice Labels
dice_label1 = Label(my_frame, text="", font=("Helvetica", 100), fg="Green")
dice_label1.grid(row=0, column=0, padx=5)
sub_dice_label1 = Label(my_frame, text="")
sub_dice_label1.grid(row=1, column=0)



# Create Roll Button
my_button = Button(root, text="Roll Dice", command=roll_dice)
my_button.pack(pady=20)

roll_dice()
root.mainloop()