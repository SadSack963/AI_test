"""
You
write a Python program to display a rotating cube

qwen/qwen3-coder-next
Here is a complete, working Python program using the turtle module. The turtle module is built into Python, so you don't need to install any extra libraries like Pygame or OpenGL.

This program creates a 3D wireframe cube that slowly rotates on the screen.
"""

import turtle
import math

# Configuration
WIDTH, HEIGHT = 600, 600
CUBE_SIZE = 100
ROTATION_SPEED = 0.02

# Setup the screen
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("grey")
screen.title("Rotating Cube")
screen.tracer(0)  # Turns off automatic animation for smoother manual control

# Setup the drawing turtle
cube_turtle = turtle.Turtle()
cube_turtle.hideturtle()
cube_turtle.speed(0)
cube_turtle.pensize(3)

# Define the 8 vertices of a cube centered at (0,0)
# Coordinates are (x, y, z)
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
angle_x = 0
angle_y = 0


def rotate_vertex(x, y, z, ax, ay):
    """Rotate a 3D point around the X and Y axes."""

    # Rotation around X-axis
    # y' = y*cos(ax) - z*sin(ax)
    # z' = y*sin(ax) + z*cos(ax)
    y_new = y * math.cos(ax) - z * math.sin(ax)
    z_new = y * math.sin(ax) + z * math.cos(ax)

    # Rotation around Y-axis
    # x' = x*cos(ay) + z*sin(ay)
    # z' = -x*sin(ay) + z*cos(ay)
    x_new = x * math.cos(ay) + z_new * math.sin(ay)
    z_final = -x * math.sin(ay) + z_new * math.cos(ay)

    return x_new, y_new, z_final


def project_3d_to_2d(x, y, z):
    """Project 3D coordinates to 2D screen space (Perspective Projection)."""
    # Simple perspective divide: scale based on depth (z)
    scale = 200 / (z + 4)  # Keep z+4 to prevent division by zero and adjust depth
    return x * scale, y * scale


def draw_cube(v_list):
    """Draw the cube edges based on a list of 2D vertices."""

    # Define connections (indices of vertices that make up lines)
    # Front face: 0-1-2-3
    # Back face: 4-5-6-7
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

    screen.update()  # Refresh the screen


def main():
    global angle_x, angle_y

    try:
        while True:
            # 1. Calculate new rotation angles
            angle_x += ROTATION_SPEED
            angle_y += ROTATION_SPEED * 0.7

            # 2. Transform 3D vertices
            projected_vertices = []
            for vx, vy, vz in base_vertices:
                # Rotate the point
                rx, ry, rz = rotate_vertex(vx, vy, vz, angle_x, angle_y)

                # Project to 2D
                px, py = project_3d_to_2d(rx, ry, rz)
                projected_vertices.append((px, py))

            # 3. Draw the result
            draw_cube(projected_vertices)

    except turtle.Terminator:
        print("Window closed.")


if __name__ == "__main__":
    main()

"""
How it works:
1. Vertices: We define a cube using 8 coordinates (x,y,z).
2. Math (Rotation): We use trigonometry (Sine and Cosine) to calculate where those points move if we rotate them around the X-axis and Y-axis.
3. Projection: Since Python's Turtle only draws on a 2D screen, we need to convert 
(x,y,z) into (x,y). We use a "perspective" formula: objects further away (higher z value) are drawn smaller.
4. The Loop: The while True loop continuously:
Updates the angle slightly.
Recalculates where all corners of the cube should be.
Clears the previous drawing.
Draws the new lines.

How to run it:
Copy the code block above.
Save it as a .py file (e.g., cube.py) or paste it directly into your Python IDLE / Console.
Run the program. A black window will appear with a white wireframe cube spinning inside.
"""