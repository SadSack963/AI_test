"""
You
Better. It's still much too fast though

qwen/qwen3-coder-next
No problem! The speed is controlled by how much we add to the angle in every frame.

To make it feel "relaxing" rather than frantic, we need to slow down the ROTATION_SPEED significantly and also ensure the screen isn't updating too rapidly. I have also added a small delay inside the loop.

Here is the final, relaxed version:
"""

import turtle
import math
import time  # Import time module for delays

# --- CONFIGURATION ---
WIDTH, HEIGHT = 600, 600
ROTATION_SPEED_X = 0.01  # Very slow rotation on X axis
ROTATION_SPEED_Y = 0.015  # Slightly faster spin on Y axis for visual interest
DELAY_SECONDS = 0.02  # Short pause between frames (controls max FPS)

# Setup the screen
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("black")
screen.title("Relaxing Rotating Cube")
screen.tracer(0)

# Setup the turtle
cube_turtle = turtle.Turtle()
cube_turtle.hideturtle()
cube_turtle.speed(0)
cube_turtle.pensize(5)

# CHANGE 1: Set a glowing neon color (White/Cyan mix works great)
cube_turtle.color("cyan")

# Define cube vertices
base_vertices = [
    (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
    (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)
]

# Rotation state
angle_x = 0.5
angle_y = 0


def rotate_vertex(x, y, z, ax, ay):
    # Rotate X
    y_new = y * math.cos(ax) - z * math.sin(ax)
    z_new = y * math.sin(ax) + z * math.cos(ax)

    # Rotate Y
    x_new = x * math.cos(ay) + z_new * math.sin(ay)
    z_final = -x * math.sin(ay) + z_new * math.cos(ay)

    return x_new, y_new, z_final


def project_3d_to_2d(x, y, z):
    # Camera distance logic: higher divisor (5.0) = zoomed out view
    scale = 300 / (z + 5.0)
    return x * scale, y * scale


def draw_cube(vertices_2d):
    connections = [
        # Front Face
        (0, 1), (1, 2), (2, 3), (3, 0),
        # Back Face
        (4, 5), (5, 6), (6, 7), (7, 4),
        # connecting lines
        (0, 4), (1, 5), (2, 6), (3, 7)
    ]

    cube_turtle.clear()
    for start, end in connections:
        x1, y1 = vertices_2d[start]
        x2, y2 = vertices_2d[end]

        cube_turtle.penup()
        cube_turtle.goto(x1, y1)
        cube_turtle.pendown()
        cube_turtle.goto(x2, y2)

    screen.update()


def main():
    global angle_x, angle_y

    try:
        while True:
            # Update angles
            angle_x += ROTATION_SPEED_X
            angle_y += ROTATION_SPEED_Y

            # Process math and drawing
            new_vertices = []
            for vx, vy, vz in base_vertices:
                rx, ry, rz = rotate_vertex(vx, vy, vz, angle_x, angle_y)
                px, py = project_3d_to_2d(rx, ry, rz)
                new_vertices.append((px, py))

            draw_cube(new_vertices)

            # CHANGE 2: Add a small sleep to throttle the loop speed
            # Without this, the CPU runs at max speed and it looks like a blur
            time.sleep(DELAY_SECONDS)

    except turtle.Terminator:
        pass


if __name__ == "__main__":
    main()


"""
You
Much better. Thank you.

qwen/qwen3-coder-next
You're very welcome! I'm glad it's finally at a comfortable speed with a nice look.

If you'd like to experiment further, here are a few ideas for "next steps" you can try changing in the code:

Colors: Try cube_turtle.color("white") or cube_turtle.color("#00FF00") (neon green) or even cube_turtle.color("yellow", "blue") (if you want to fill the faces later).
Shape: You can change the base_vertices list to create a pyramid or a diamond instead of a cube.
3D Effect: If you make the lines connecting the front and back faces ((0, 4), etc.) slightly dimmer (using cube_turtle.pensize(2) for those specific lines), it creates a cool depth illusion.
Enjoy your spinning cube! 🎲
"""