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
