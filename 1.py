import tkinter as tk
from helper import greet

def click():
    text.set(greet(name.get()))

root = tk.Tk()
text = tk.StringVar()
name = tk.StringVar()
tk.Label(root, text="Enter your name").pack()
tk.Entry(root, textvariable = name).pack()
tk.Button(root, command=click, text="click me").pack()
tk.Label(root, textvariable=text).pack()

root.mainloop()
