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
