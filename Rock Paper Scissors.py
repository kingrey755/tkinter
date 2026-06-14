from tkinter import *
from random import randint
from tkinter import ttk
from tkinter import messagebox


root = Tk()
root.title("Rock, Paper, Scissors")
root.geometry("900x600")
# Change bg to white
root.config(bg="white")

# Spin function
def spin():
    pick_number = randint(0, 2)
    image_label.config(text=unicode_list[pick_number], font=("Helvetica", 200))

    # Determine the current situation

    # 0 = Rock
    # 1 = Paper
    # 2 = Scissors

    # Convert dropdown box choice to 0, 1 or 2
    if user_choice.get() == "Rock":
        user_choice_value = 0

    elif user_choice.get() == "Paper":
        user_choice_value = 1

    else:
        user_choice_value = 2

    # Determine if we won or lost
    ####Rock####
    if user_choice_value == 0: # Rock
        if pick_number == 0:
            messagebox.showinfo("Rock, Paper, Scissors", "It is a tie!!\nSpin again")

        elif pick_number == 1: # Paper
            messagebox.showinfo("Rock, Paper, Scissors", "Paper beats Rock\nComputer wins!!")

        elif pick_number == 2: # Scissors
            messagebox.showinfo("Rock, Paper, Scissors", "Rock Beats Scissors\nYou win!!")

        
        ####Paper####
        if user_choice_value == 1: # Paper
            if pick_number == 1:
                messagebox.showinfo("Rock, Paper, Scissors", "It is a tie!!\nSpin again")

            elif pick_number == 0: # Rock
                messagebox.showinfo("Rock, Paper, Scissors", "Paper beats Rock\nComputer wins!!")

            elif pick_number == 2: # Scissors
                messagebox.showinfo("Rock, Paper, Scissors", "Scissors Beats Paper\nYou win!!")


        ####Scissors####
        if user_choice_value == 2: # Scissors
            if pick_number == 2:
                messagebox.showinfo("Rock, Paper, Scissors", "It is a tie!!\nSpin again")

            elif pick_number == 1: # Paper
                messagebox.showinfo("Rock, Paper, Scissors", "Scissors beats Paper\nComputer wins!!")

            elif pick_number == 0: # Rock
                messagebox.showinfo("Rock, Paper, Scissors", "Rock Beats Scissors\nYou win!!")
            




# Define images 
rock = "🪨"
paper = "📄"
scissors = "✂️"

# Add Images to a list
unicode_list = [rock, paper, scissors]

# pick random num between 0 and 2
pick_number = randint(0, 2)

# Throw up image at start
image_label = Label(root, text=unicode_list[pick_number], font=("Helvetica", 200))
image_label.pack(pady=20)

# Make our Choice
user_choice = ttk.Combobox(root, values=("Rock", "Paper", "Scissors"))
user_choice.current(0)
user_choice.pack(pady=20)


# Create button to randomly spin
spin_button = Button(root, text="Spin!", command=spin, font=("Ariel", 24))
spin_button.pack(pady=10)

# Label for showing if you won or not
win_lose_label = Label(root, text="", font=("Helvetica", 18), bg="white")
win_lose_label.pack(pady=50)

root.mainloop()