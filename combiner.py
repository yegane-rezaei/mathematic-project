

# --- START 1.py ---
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

# --- END 1.py ---


# --- START ellipsoid.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_ellipsoid(master):
    """Draws an ellipsoid with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the ellipsoid
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    a_param = 4.0  # Radius along the x-axis
    b_param = 2.0  # Radius along the y-axis
    c_param = 1.0  # Radius along the z-axis

    # Generate points for the ellipsoid
    u = np.linspace(0, np.pi, 100)
    v = np.linspace(0, 2 * np.pi, 100)
    U, V = np.meshgrid(u, v)

    X = x_center + a_param * np.sin(U) * np.cos(V)
    Y = y_center + b_param * np.sin(U) * np.sin(V)
    Z = z_center + c_param * np.cos(U)

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='lightcoral', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Ellipsoid)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Ellipsoid Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="بیضی وار", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the ellipsoid right after window is created
    draw_ellipsoid(frame)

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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()

# --- END ellipsoid.py ---


# --- START ellipticalCylinder.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_elliptical_cylinder(master):
    """Draws an elliptical cylinder with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the elliptical cylinder
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    a_param = 2.0  # Semi-major axis
    b_param = 1.0  # Semi-minor axis
    height = 5.0   # Height of the cylinder

    # Generate points for the elliptical cylinder
    theta = np.linspace(0, 2 * np.pi, 100)
    z = np.linspace(0, height, 100)
    Theta, Z = np.meshgrid(theta, z)
    X = x_center + a_param * np.cos(Theta)
    Y = y_center + b_param * np.sin(Theta)

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='lightcoral', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Elliptical Cylinder)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Elliptical Cylinder Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="استوانه بیضوی", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the elliptical cylinder right after window is created
    draw_elliptical_cylinder(frame)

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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all") # lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()

# --- END ellipticalCylinder.py ---


# --- START ellipticCone.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_elliptical_cone(master):
    """Draws an elliptical cone with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the elliptical cone
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    a_param = 2.5  # Radius along the x-axis
    b_param = 1.8  # Radius along the y-axis
    cone_height = 6.0  # Height of the cone

    # Generate points for the elliptical cone
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, cone_height, 100)

    U, V = np.meshgrid(u, v)

    X = x_center + (a_param * V / cone_height) * np.cos(U)
    Y = y_center + (b_param * V / cone_height) * np.sin(U)
    Z = z_center + V

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='mediumseagreen', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Elliptical Cone)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Elliptical Cone Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)


    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")


    # Title Label
    title_label = tk.Label(frame, text="مخروط بیضوی", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the elliptical cone right after window is created
    draw_elliptical_cone(frame)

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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')


    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()

# --- END ellipticCone.py ---


# --- START hyperbolicCylinder.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_hyperbolic_cylinder(master):
    """Draws a hyperbolic cylinder with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the hyperbolic cylinder
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    a_param = 2.0  # Scaling factor
    b_param = 1.0  # Scaling factor for Hyperbola
    height = 5.0  # Height of the cylinder
    x_range = 5.0  # X Range for Hyperbola

    # Generate points for the hyperbolic cylinder
    u = np.linspace(-x_range, x_range, 100)
    v = np.linspace(0, height, 100)
    U, V = np.meshgrid(u, v)
    X = x_center + a_param * np.cosh(U)
    Y = y_center + b_param * np.sinh(U)
    Z = z_center + V

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='lightblue', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Hyperbolic Cylinder)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Hyperbolic Cylinder Drawer")
    root.resizable(False, False)


    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)


    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="استوانه هذلولی", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the hyperbolic cylinder right after window is created
    draw_hyperbolic_cylinder(frame)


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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all") # lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()


# --- END hyperbolicCylinder.py ---


# --- START hyperbolicParaboloid.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_hyperbolic_paraboloid(master):
    """Draws a hyperbolic paraboloid (saddle surface) with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the hyperbolic paraboloid
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    scale_factor = 0.4  # Adjusted scaling factor for better visualization
    x_range = 6.0  # Increased x_range
    y_range = 6.0  # Increased y_range

    # Generate points for the hyperbolic paraboloid
    x = np.linspace(-x_range, x_range, 100)
    y = np.linspace(-y_range, y_range, 100)
    X, Y = np.meshgrid(x, y)
    Z = z_center + scale_factor * (X**2 - Y**2)  # Equation for the hyperbolic paraboloid

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='lightgreen', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Hyperbolic Paraboloid)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Hyperbolic Paraboloid Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # Create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="سهمی وار هذلولی", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the hyperbolic paraboloid right after window is created
    draw_hyperbolic_paraboloid(frame)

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

    # Set window geometry
    root.geometry(f"{window_width}x{window_height}")

    # Move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # Lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()

# --- END hyperbolicParaboloid.py ---


# --- START oneSheetHyperboloid.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_one_sheet_hyperboloid(master):
    """Draws a one-sheet hyperboloid with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the one-sheet hyperboloid
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    a_param = 3.0  # Radius along the x-axis
    b_param = 1.5  # Radius along the y-axis
    c_param = 2.0  # Radius along the z-axis

    # Generate points for the one-sheet hyperboloid
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(-4, 4, 100)  # More extended range for hyperboloid
    U, V = np.meshgrid(u, v)

    X = x_center + a_param * np.cosh(V) * np.cos(U)
    Y = y_center + b_param * np.cosh(V) * np.sin(U)
    Z = z_center + c_param * np.sinh(V)

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='lightcyan', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (One-Sheet Hyperboloid)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("One-Sheet Hyperboloid Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="هذلولی وار یکپارچه", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the one-sheet hyperboloid right after window is created
    draw_one_sheet_hyperboloid(frame)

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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()

# --- END oneSheetHyperboloid.py ---


# --- START parabolicCylinder.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_parabolic_cylinder(master):
    """Draws a parabolic cylinder with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the parabolic cylinder
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    a_param = 2.0  # Scaling factor for the parabolic curve
    height = 5.0  # Height of the cylinder
    x_range = 5.0  # Range of x

    # Generate points for the parabolic cylinder
    x = np.linspace(-x_range, x_range, 100)
    y = np.linspace(0, height, 100)

    X, Y = np.meshgrid(x, y)
    Z = z_center + a_param * X ** 2  # Parabola along the Z-X plane, Y-axis straight

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='lightgreen', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Parabolic Cylinder)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Parabolic Cylinder Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="استوانه سهموی", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the parabolic cylinder right after window is created
    draw_parabolic_cylinder(frame)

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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # lower the background
    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()

# --- END parabolicCylinder.py ---


# --- START paraboloid.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_paraboloid(master):
    """Draws a paraboloid with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the paraboloid
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    scale_factor = 0.2  # Adjusted scaling factor for the paraboloid
    x_range = 6.0
    y_range = 6.0

    # Generate points for the paraboloid
    x = np.linspace(-x_range, x_range, 100)
    y = np.linspace(-y_range, y_range, 100)
    X, Y = np.meshgrid(x, y)
    Z = z_center + scale_factor * (X**2 + Y**2)  # Equation for the paraboloid, opens upwards along Z

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X, Y, Z, color='coral', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Paraboloid)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Paraboloid Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="سهمی وار", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the paraboloid right after window is created
    draw_paraboloid(frame)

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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()


# --- END paraboloid.py ---


# --- START shapeMenu.py ---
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

# --- END shapeMenu.py ---


# --- START twoSheetHyperboloid.py ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import font


def create_gradient_background(canvas, width, height, color1, color2):
    """Creates a gradient background on the canvas."""
    for i in range(height):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / height)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / height)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / height)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, width, i, fill=color)


def draw_two_sheet_hyperboloid(master):
    """Draws a two-sheet hyperboloid with fixed parameters."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Parameters for the two-sheet hyperboloid
    x_center = 0.0
    y_center = 0.0
    z_center = 0.0
    a_param = 3.0  # Radius along the x-axis
    b_param = 1.5  # Radius along the y-axis
    c_param = 2.0  # Radius along the z-axis

    # Generate points for the two-sheet hyperboloid
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(1.2, 4, 100)  # Adjusted v range
    U, V = np.meshgrid(u, v)

    # We need to create the top and bottom
    X1 = x_center + a_param * np.sinh(V) * np.cos(U)
    Y1 = y_center + b_param * np.sinh(V) * np.sin(U)
    Z1 = z_center + c_param * np.cosh(V)

    X2 = x_center + a_param * np.sinh(-V) * np.cos(U)
    Y2 = y_center + b_param * np.sinh(-V) * np.sin(U)
    Z2 = z_center - c_param * np.cosh(V)

    # Update function for animation
    def update(frame):
        ax.clear()
        ax.plot_surface(X1, Y1, Z1, color='lightcoral', alpha=0.6)
        ax.plot_surface(X2, Y2, Z2, color='lightcoral', alpha=0.6)
        ax.view_init(elev=20, azim=frame)
        ax.set_title(' (Two-Sheet Hyperboloid)')
        ax.set_xlabel('X axis')
        ax.set_ylabel('Y axis')
        ax.set_zlabel('Z axis')

    # Animation
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

    # Display in Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=master)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def create_window():
    """Creates the Tkinter window."""
    global root
    root = tk.Tk()
    root.title("Two-Sheet Hyperboloid Drawer")
    root.resizable(False, False)

    # Canvas for gradient background
    canvas = tk.Canvas(root, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # create the frame to hold the chart
    frame = tk.Frame(canvas, bd=0, highlightthickness=0)

    # Custom font
    try:
        title_font = font.Font(family="B Titr", size=20, weight="bold")
    except tk.TclError:
        print("Warning: 'B Titr' font not found. Using default font.")
        title_font = font.Font(size=20, weight="bold")

    # Title Label
    title_label = tk.Label(frame, text="هذلولی وار دوپارچه", font=title_font, fg="#333333")
    title_label.pack(pady=15)

    # Draw the two-sheet hyperboloid right after window is created
    draw_two_sheet_hyperboloid(frame)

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
    root.geometry(f"{window_width}x{window_height}")

    # move the frame to center
    frame_window = canvas.create_window(window_width // 2, window_height // 2, window=frame, anchor='center')

    # Gradient background after the widgets are placed
    create_gradient_background(canvas, window_width, window_height, "#e6f7ff", "#ccf2ff")
    canvas.lower("all")  # lower the background

    # Start Tkinter main loop
    root.mainloop()


# Run program
if __name__ == "__main__":
    create_window()

# --- END twoSheetHyperboloid.py ---
