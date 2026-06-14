from tkinter import *
import platform
import pyttsx3 
import sys

engine = pyttsx3.init()
engine.setProperty("rate",125)



root = Tk()
root.title("System Info")
root.geometry("600x300")
root.config(bg="black")

info = f"System: {platform.system()}\n \
User Name: {platform.node()}\n \
Release: {platform.release()}\n \
Version: {platform.version()}\n \
Machine: {platform.machine()}\n \
Processor: {platform.processor()}\n \
"
print(info)
engine.say(info)
engine.runAndWait()

my_label = Label(root, text=info, font=("Helvetica", 14), fg="blue", bg="black")
my_label.pack(pady=20)

root.mainloop()