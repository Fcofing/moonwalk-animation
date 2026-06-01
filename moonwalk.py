from tkinter import *
import time
import math

# Window settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 700

# Animation settings
FRAME_DELAY = 0.03
TOTAL_FRAMES = 1000

# Character settings
START_X = 950
GROUND_Y = 500


def main():
    """
    Main function that creates the window,
    canvas, and starts the animation.
    """

    window = Tk()
    window.title("Michael Jackson Moonwalk")

    canvas = Canvas(
        window,
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
        bg="black"
    )

    canvas.pack()

    animate_scene(canvas)

    window.mainloop()


def animate_scene(canvas):
    """
    Main animation loop.
    """

    frame = 0

    while frame < TOTAL_FRAMES:

        canvas.delete("all")

        draw_background(canvas)

        # Character slides backwards
        character_x = START_X - (frame * 1.5)

        # Smooth walking cycle
        cycle = math.sin(frame * 0.15)

        front_leg = cycle * 28
        back_leg = -cycle * 28

        knee_bend_front = abs(cycle) * 18
        knee_bend_back = abs(-cycle) * 18

        heel_front = cycle > 0
        heel_back = cycle < 0

        draw_michael_jackson(
            canvas,
            character_x,
            GROUND_Y,
            front_leg,
            back_leg,
            knee_bend_front,
            knee_bend_back,
            heel_front,
            heel_back
        )

        canvas.update()

        time.sleep(FRAME_DELAY)

        frame += 1


def draw_background(canvas):
    """
    Draws the stage, lights, audience,
    and band silhouettes.
    """

    # Back wall
    canvas.create_rectangle(
        0,
        0,
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        fill="#111111",
        outline=""
    )

    # Stage floor
    canvas.create_rectangle(
        0,
        500,
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        fill="#442211",
        outline=""
    )

    # Neon lights
    light_x = 0

    while light_x < WINDOW_WIDTH:

        canvas.create_rectangle(
            light_x,
            0,
            light_x + 40,
            500,
            fill="#220022",
            outline=""
        )

        canvas.create_line(
            light_x + 20,
            0,
            light_x + 20,
            500,
            fill="#ff00ff",
            width=2
        )

        light_x += 120

    # Spotlights
    draw_spotlight(canvas, 150, 50)
    draw_spotlight(canvas, 500, 30)
    draw_spotlight(canvas, 900, 60)

    # Band silhouettes
    draw_band_member(canvas, 180, 420)
    draw_band_member(canvas, 320, 430)
    draw_drummer(canvas, 1050, 420)

    # Audience
    audience_x = 0

    while audience_x < WINDOW_WIDTH:

        canvas.create_oval(
            audience_x,
            620,
            audience_x + 40,
            670,
            fill="black",
            outline=""
        )

        audience_x += 35


def draw_spotlight(canvas, x, y):
    """
    Draws a stage spotlight.
    """

    canvas.create_polygon(
        x,
        y,
        x - 140,
        500,
        x + 140,
        500,
        fill="#333333",
        outline=""
    )


def draw_band_member(canvas, x, y):
    """
    Draws a band silhouette.
    """

    # Head
    canvas.create_oval(
        x - 15,
        y - 90,
        x + 15,
        y - 60,
        fill="black",
        outline=""
    )

    # Body
    canvas.create_line(
        x,
        y - 60,
        x,
        y + 20,
        fill="black",
        width=10
    )

    # Arms
    canvas.create_line(
        x,
        y - 20,
        x - 40,
        y,
        fill="black",
        width=8
    )

    canvas.create_line(
        x,
        y - 20,
        x + 40,
        y,
        fill="black",
        width=8
    )

    # Legs
    canvas.create_line(
        x,
        y + 20,
        x - 20,
        y + 80,
        fill="black",
        width=8
    )

    canvas.create_line(
        x,
        y + 20,
        x + 20,
        y + 80,
        fill="black",
        width=8
    )

    # Guitar
    canvas.create_oval(
        x + 20,
        y - 10,
        x + 70,
        y + 40,
        fill="#222222",
        outline=""
    )


def draw_drummer(canvas, x, y):
    """
    Draws a drummer silhouette.
    """

    # Drums
    canvas.create_oval(
        x - 50,
        y,
        x + 50,
        y + 60,
        fill="#222222",
        outline=""
    )

    canvas.create_oval(
        x - 80,
        y - 20,
        x - 20,
        y + 20,
        fill="#222222",
        outline=""
    )

    canvas.create_oval(
        x + 20,
        y - 20,
        x + 80,
        y + 20,
        fill="#222222",
        outline=""
    )

    # Head
    canvas.create_oval(
        x - 15,
        y - 100,
        x + 15,
        y - 70,
        fill="black",
        outline=""
    )


def draw_michael_jackson(
    canvas,
    x,
    y,
    front_leg,
    back_leg,
    knee_front,
    knee_back,
    heel_front,
    heel_back
):
    """
    Draws Michael Jackson with articulated joints.
    """

    draw_shadow(canvas, x, y)

    # Legs first
    draw_leg(
        canvas,
        x - 5,
        y,
        front_leg,
        knee_front,
        heel_front
    )

    draw_leg(
        canvas,
        x + 5,
        y,
        back_leg,
        knee_back,
        heel_back
    )

    # Body
    draw_torso(canvas, x, y)

    # Arms
    draw_arm(canvas, x - 15, y - 120, -35)
    draw_arm(canvas, x + 15, y - 110, 20)

    # Head and hat
    draw_head(canvas, x, y)
    draw_hat(canvas, x, y)


def draw_shadow(canvas, x, y):
    """
    Draws shadow under character.
    """

    canvas.create_oval(
        x - 70,
        y + 10,
        x + 50,
        y + 40,
        fill="#111111",
        outline=""
    )


def draw_torso(canvas, x, y):
    """
    Draws torso and jacket.
    """

    canvas.create_polygon(
        x - 25,
        y - 160,

        x + 30,
        y - 150,

        x + 20,
        y - 40,

        x - 15,
        y - 40,

        fill="black",
        outline="white"
    )

    # White shirt
    canvas.create_line(
        x + 3,
        y - 150,
        x + 3,
        y - 50,
        fill="white",
        width=3
    )


def draw_head(canvas, x, y):
    """
    Draws side profile head.
    """

    canvas.create_oval(
        x - 10,
        y - 220,
        x + 25,
        y - 180,
        fill="#f1c27d",
        outline=""
    )

    # Nose
    canvas.create_polygon(
        x + 22,
        y - 205,

        x + 35,
        y - 198,

        x + 22,
        y - 192,

        fill="#f1c27d",
        outline=""
    )

    # Eye
    canvas.create_oval(
        x + 10,
        y - 205,
        x + 14,
        y - 201,
        fill="black",
        outline=""
    )

    # Hair
    canvas.create_arc(
        x - 20,
        y - 225,
        x + 20,
        y - 170,
        start=90,
        extent=180,
        fill="black",
        outline=""
    )


def draw_hat(canvas, x, y):
    """
    Draws Michael Jackson hat.
    """

    canvas.create_rectangle(
        x - 30,
        y - 235,
        x + 30,
        y - 225,
        fill="black",
        outline=""
    )

    canvas.create_rectangle(
        x - 15,
        y - 265,
        x + 15,
        y - 235,
        fill="black",
        outline=""
    )


def draw_arm(canvas, shoulder_x, shoulder_y, direction):
    """
    Draws articulated arm with elbow.
    """

    elbow_x = shoulder_x + direction
    elbow_y = shoulder_y + 35

    hand_x = elbow_x + direction
    hand_y = elbow_y + 35

    # Upper arm
    canvas.create_line(
        shoulder_x,
        shoulder_y,
        elbow_x,
        elbow_y,
        fill="black",
        width=8
    )

    # Lower arm
    canvas.create_line(
        elbow_x,
        elbow_y,
        hand_x,
        hand_y,
        fill="black",
        width=8
    )

    # White glove
    canvas.create_oval(
        hand_x - 6,
        hand_y - 6,
        hand_x + 6,
        hand_y + 6,
        fill="white",
        outline=""
    )


def draw_leg(canvas, hip_x, hip_y, direction, bend, heel_up):
    """
    Draws articulated leg with knee.
    """

    # Knee position
    knee_x = hip_x + direction
    knee_y = hip_y - 70 + bend

    # Foot position
    foot_x = knee_x + direction * 0.5
    foot_y = hip_y + 5

    # Upper leg
    canvas.create_line(
        hip_x,
        hip_y - 40,
        knee_x,
        knee_y,
        fill="black",
        width=10
    )

    # Lower leg
    canvas.create_line(
        knee_x,
        knee_y,
        foot_x,
        foot_y,
        fill="black",
        width=10
    )

    # Shoe
    if heel_up:

        canvas.create_polygon(
            foot_x - 20,
            foot_y,

            foot_x + 10,
            foot_y - 10,

            foot_x + 20,
            foot_y,

            foot_x - 10,
            foot_y + 10,

            fill="white",
            outline=""
        )

    else:

        canvas.create_rectangle(
            foot_x - 20,
            foot_y - 5,
            foot_x + 20,
            foot_y + 5,
            fill="white",
            outline=""
        )


if __name__ == '__main__':
    main()