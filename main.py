import tkinter as tk
from tkinter import font
import shapeMenu  # Import the shapeMenu module


def start_application():
    """Opens the shape menu window."""
    root.destroy()  # Close the start window
    shapeMenu.create_shape_menu_window()


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def create_rounded_button(frame, text, command):
    """Creates a rounded button."""
    button = tk.Button(frame, text=text, command=command, bg='#4CAF50', fg='white', relief='flat', padx=20, pady=10)

    button.bind("<Enter>", lambda e: button.config(bg='#45a049'))
    button.bind("<Leave>", lambda e: button.config(bg='#4CAF50'))

    return button


# Create the main window
root = tk.Tk()
root.title("Main Menu")
root.geometry("500x400")  # Window size
root.resizable(False, False)  # Disable resizing

# Create Canvas for the background
canvas = tk.Canvas(root, width=500, height=400, highlightthickness=0)
canvas.pack()

# Create gradient background
create_gradient_background(canvas, 500, 400, "#e6f7ff", "#ccf2ff")

# Create a frame for better organization
frame = tk.Frame(canvas, bd=0, highlightthickness=0)
frame_window = canvas.create_window(250, 200, window=frame)  # Centered frame


# Custom fonts
try:
    title_font = font.Font(family="B Titr", size=20, weight="bold")
    text_font = font.Font(family="B Nazanin", size=16)
except tk.TclError:
    title_font = font.Font(size=20, weight="bold")  # Fallback font
    text_font = font.Font(size=16)


# Texts with enhanced styling
title_label = tk.Label(frame, text="طراحی سه بعدی متحرک رویه های درجه دو", font=title_font, fg='#333333')
title_label.pack(pady=10)

subtitle_label = tk.Label(frame, text="از فصل دوم ریاضی دو", font=text_font, fg='#555555')
subtitle_label.pack(pady=10)

author_label = tk.Label(frame, text="تهیه شده توسط یگانه رضائی", font=text_font, fg='#555555')
author_label.pack(pady=5)

professor_label = tk.Label(frame, text="استاد محترم: دکتر مریم احسنی", font=text_font, fg='#555555')
professor_label.pack(pady=30)

# Start button
start_button = create_rounded_button(frame, "شروع", start_application)
start_button.pack(pady=10)


# Start the Tkinter main loop
root.mainloop()
