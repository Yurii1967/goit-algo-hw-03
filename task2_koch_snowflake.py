# KOCH SNOWFLAKE FRACTAL GENERATOR
#!/usr/bin/env python3
"""
Task 2.
Koch snowflake fractal using recursion.
"""

import argparse
import turtle
import math


def koch_curve(t: turtle.Turtle, length: float, level: int) -> None:
    if level == 0:
        t.forward(length)
        return

    length /= 3
    koch_curve(t, length, level - 1)
    t.left(60)
    koch_curve(t, length, level - 1)
    t.right(120)
    koch_curve(t, length, level - 1)
    t.left(60)
    koch_curve(t, length, level - 1)


def draw_snowflake(level: int, side: float = 300) -> None:
    screen = turtle.Screen()
    screen.title(f"Koch Snowflake | Level {level}")

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

    height = side * math.sqrt(3) / 2
    t.penup()
    t.goto(-side / 2, -height / 3)
    t.pendown()

    for _ in range(3):
        koch_curve(t, side, level)
        t.right(120)

    screen.mainloop()


def main() -> None:
    parser = argparse.ArgumentParser(description="Draw Koch snowflake fractal.")
    parser.add_argument(
        "--level", type=int, default=3, help="Recursion level (>= 0)"
    )
    args = parser.parse_args()

    if args.level < 0:
        print("[FATAL] Recursion level must be >= 0")
        return

    draw_snowflake(args.level)


if __name__ == "__main__":
    main()
