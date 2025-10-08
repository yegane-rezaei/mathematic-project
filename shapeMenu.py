import tkinter as tk
import subprocess
import sys
from tkinter import font


def run_python_file(filename):
    """Runs the python file."""
    try:
        subprocess.Popen([sys.executable, filename], creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    except Exception as e:
        print(f"Failed to execute {filename} : {e}")


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def create_rounded_button(frame, text, command):
    """Creates a rounded button with shadow effect."""
    try:
        button_font = font.Font(family="B Nazanin", size=14, weight="bold")
    except tk.TclError:
        print("Warning: 'B Nazanin' font not found. Using default font.")
        button_font = font.Font(size=14, weight="bold")

    button = tk.Button(frame,
                       text=text,
                       command=command,
                       font=button_font,
                       bg='#4CAF50',
                       fg='white',
                       activebackground='#45a049',
                       relief='flat',
                       borderwidth=0,
                       width=15,  # Adjust width as needed
                       height=2  # Maintain height for consistency
                       )

    button.bind("<Enter>", lambda e: button.config(bg='#45a049'))
    button.bind("<Leave>", lambda e: button.config(bg='#4CAF50'))

    return button


def create_shape_menu_window():
    """Creates the shape menu window."""
    shape_menu_root = tk.Tk()
    shape_menu_root.title("Shape Menu")
    shape_menu_root.resizable(False, False)

    # Create a canvas for the gradient background
    canvas = tk.Canvas(shape_menu_root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)  # Fill both directions and expand

    # Create a frame to hold the buttons
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="منوی شکل ها", font=title_font, fg="#333333")
    title_label.grid(row=0, column=0, columnspan=3, pady=15)

    # button list
    button_texts = [
        ("استوانه سهموی", 'parabolicCylinder.py'),
        ("استوانه بیضوی", "ellipticalCylinder.py"),
        ("استوانه هذلولی", "hyperbolicCylinder.py"),
        ("بیضی وار", "ellipsoid.py"),
        ("هذلولی وار یکپارچه", "oneSheetHyperboloid.py"),
        ("هذلولی وار دوپارچه", "twoSheetHyperboloid.py"),
        ("مخروط بیضوی", "ellipticCone.py"),
        ("سهمی وار", "paraboloid.py"),
        ("سهمی وار هذلولی (زین اسبی)", "hyperbolicParaboloid.py")
    ]

    # Creating buttons in a grid layout
    num_columns = 3  # Number of columns
    for index, (text, file) in enumerate(button_texts):
        row = index // num_columns + 1
        col = index % num_columns
        button = create_rounded_button(frame, text, lambda f=file: run_python_file(f))
        button.grid(row=row, column=col, padx=10, pady=5)

    # Update idletasks to get correct frame size before creating the gradient
    frame.update_idletasks()

    # Get the actual dimensions of the frame with content
    frame_width = frame.winfo_reqwidth()
    frame_height = frame.winfo_reqheight()

    # Add extra padding for margin around frame
    padding_x = 40
    padding_y = 40

    # Calculate total window dimensions
    window_width = frame_width + 2 * padding_x
    window_height = frame_height + 2 * padding_y

    # set window geometry
    shape_menu_root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # create the background after all widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # lower the background

    shape_menu_root.mainloop()


if __name__ == "__main__":
    create_shape_menu_window()
