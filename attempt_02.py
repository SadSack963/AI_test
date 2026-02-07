"""
You
You seem to have forgotten to set the cube colour. It seems to be a black cube on a black background. Also, the cube is rotating really fast!

qwen/qwen3-coder-next
You are absolutely right—my apologies!

The Color Issue: The turtle module defaults to drawing in "black" ink. Since I set the background to "black," the cube was invisible.
The Speed Issue: The rotation speed variable was too high for the frame rate of the screen loop.
Here is the corrected, fully functional code. I have changed the Pen Color to bright cyan and slowed down the Rotation Speed significantly.
"""

import turtle
import math

# --- CONFIGURATION ---
WIDTH, HEIGHT = 600, 600
CUBE_SIZE = 100
ROTATION_SPEED = 0.02  # Reduced slightly for smoother viewing
AXIS_ROTATION_Y = 0.015  # Separate speed for Y-axis to create a nicer "spin"

# Setup the screen
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("black")
screen.title("Rotating Cube - Colored Version")
screen.tracer(0)  # Manual update loop for performance

# Setup the drawing turtle
cube_turtle = turtle.Turtle()
cube_turtle.hideturtle()
cube_turtle.speed(0)
cube_turtle.pensize(4)

# CHANGE 1: Set a visible color (Cyan/Light Blue)
cube_turtle.color("cyan")

# Define the 8 vertices of a cube centered at (0,0,0)
base_vertices = [
    (-1, -1, -1),
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, 1),
    (1, -1, 1),
    (1, 1, 1),
    (-1, 1, 1)
]

# Initialize rotation angles
angle_x = 0.5  # Start at a slight angle to show depth immediately
angle_y = 0


def rotate_vertex(x, y, z, ax, ay):
    """Rotate a 3D point around the X and Y axes."""
    # Rotation around X-axis
    y_new = y * math.cos(ax) - z * math.sin(ax)
    z_new = y * math.sin(ax) + z * math.cos(ax)

    # Rotation around Y-axis
    x_new = x * math.cos(ay) + z_new * math.sin(ay)
    z_final = -x * math.sin(ay) + z_new * math.cos(ay)

    return x_new, y_new, z_final


def project_3d_to_2d(x, y, z):
    """Project 3D coordinates to 2D screen space."""
    # The divisor (4.0) controls how "far away" the camera is.
    # Higher number = flatter look, Lower number = stronger perspective.
    scale = 300 / (z + 4.5)
    return x * scale, y * scale


def draw_cube(v_list):
    """Draw the cube edges based on a list of 2D vertices."""

    # Define connections (indices of vertices that make up lines)
    # Order: Front Face -> Back Face -> Connectors
    connections = [
        (0, 1), (1, 2), (2, 3), (3, 0),  # Front Face
        (4, 5), (5, 6), (6, 7), (7, 4),  # Back Face
        (0, 4), (1, 5), (2, 6), (3, 7)  # Connecting lines
    ]

    cube_turtle.clear()

    for start, end in connections:
        x1, y1 = v_list[start]
        x2, y2 = v_list[end]

        cube_turtle.penup()
        cube_turtle.goto(x1, y1)
        cube_turtle.pendown()
        cube_turtle.goto(x2, y2)

    screen.update()


def main():
    global angle_x, angle_y

    try:
        while True:
            # Update rotation angles
            angle_x += ROTATION_SPEED
            angle_y += AXIS_ROTATION_Y

            # Calculate transformed vertices
            projected_vertices = []
            for vx, vy, vz in base_vertices:
                rx, ry, rz = rotate_vertex(vx, vy, vz, angle_x, angle_y)
                px, py = project_3d_to_2d(rx, ry, rz)
                projected_vertices.append((px, py))

            # Draw the cube
            draw_cube(projected_vertices)

    except turtle.Terminator:
        print("Window closed.")


if __name__ == "__main__":
    main()

"""
Key Changes Made:
1. cube_turtle.color("cyan"): Added this line in the setup section. You can change "cyan" to "white", "red", "lime", or any other valid color string.
2. Adjustments to ROTATION_SPEED: Reduced ROTATION_SPEED to 0.02 and added a separate variable for the Y-axis spin. This makes the cube rotate smoothly without spinning out of control.
3. Adjusted Camera Distance: Changed the projection divisor from 4 to 4.5. This pushes the cube back slightly so you can see it more clearly when the program starts (it prevents the front face from clipping through the center too much).
"""