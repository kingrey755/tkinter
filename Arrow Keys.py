from tkinter import *

root = Tk()
root.title("Canvas - Arrow Keys")
root.geometry("800x600")




w = 800
h = 600
x = w//2
y = h//2

my_canvas = Canvas(width=w, height=h, bg="lime")
my_canvas.pack(pady=20)

my_mouse = my_canvas.create_oval(x, y, x+10, y+10)


def left(event):
    x = -10
    y = 0
    my_canvas.move(my_mouse, x, y)

def right(event):
    x = 10
    y = 0
    my_canvas.move(my_mouse, x, y)

def up(event):
    x = 0
    y = -10
    my_canvas.move(my_mouse, x, y)

def down(event):
    x = 0
    y = 10
    my_canvas.move(my_mouse, x, y)

def space(event):
    x = 0
    y = 10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = -10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = 10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = -10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = 10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = -10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = 10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = -10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = 10
    my_canvas.move(my_mouse, x, y)

    x = 0
    y = -10
    my_canvas.move(my_mouse, x, y)

    


root.bind("<Left>", left)
root.bind("<Right>", right)
root.bind("<Up>", up)
root.bind("<Down>", down)
root.bind("<Space>", space)



root.mainloop()