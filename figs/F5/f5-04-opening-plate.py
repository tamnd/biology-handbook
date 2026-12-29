"""F5, Chapter 4, fig:f5-04-opening-plate (index.md). A pond that duckweed covers by half, and one plant enlarged."""

import math
import random

from _f5_04 import CODE, GREEN, WET, oval, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.75)
X, Y, A, B = 1.55, 1.32, 1.45, 0.78


def shore(t):
    """The bank of the pond, seen at a slant."""
    k = 1 + 0.035 * math.sin(3 * t + 0.6) + 0.025 * math.sin(5 * t)
    return X + A * k * math.cos(t), Y + B * k * math.sin(t)


def reed(c, x, y, tall, lean):
    c.path([(x, y), (x + 0.3 * lean, y + 0.6 * tall), (x + lean, y + tall)], color="plastid", width=0.9)


@figure("f5-04-opening-plate", size=SIZE,
        alt="A drawing of a pond. The left half of the water is covered with a mat of small green discs, and the right"
            " half is open. A circle on the right shows a plant enlarged: a flat oval frond with a smaller daughter"
            " frond at its side and one thin root that hangs down into the water.")
def plate(c):
    sheet(c, *SIZE)
    bank = [shore(2 * math.pi * k / 90) for k in range(90)]
    c.polygon([(X + 1.07 * (x - X), Y - 0.02 + 1.1 * (y - Y)) for x, y in bank], fill=tint("ink", 0.86), color="muted",
              width=0.6)
    c.polygon(bank, fill=WET, color="muted", width=0.8)
    # the mat: small discs on a grid with a little scatter, up to the middle of the pond
    rnd = random.Random(7)
    for i in range(60):
        for j in range(34):
            x = X - A * 1.1 + 0.052 * i + 0.026 * (j % 2) + rnd.uniform(-0.007, 0.007)
            y = Y - B * 1.1 + 0.052 * j + rnd.uniform(-0.007, 0.007)
            t = math.atan2((y - Y) / B, (x - X) / A)
            px, py = shore(t)
            inside = math.hypot((x - X) / A, (y - Y) / B) < 0.965 * math.hypot((px - X) / A, (py - Y) / B)
            if inside and x < X + 0.05 * math.sin(6 * y):
                c.polygon(oval(x, y, 0.027, 0.02, rnd.uniform(-30, 30), 10), fill=GREEN, color="plastid", width=0.25)
    for x0, y0, wide in ((2.0, 1.5, 0.3), (2.35, 1.15, 0.28), (1.85, 0.98, 0.25), (2.05, 1.8, 0.24)):
        c.segment((x0, y0), (x0 + wide, y0), color="water", width=0.6)
    for k in range(9):
        x, y = shore(0.55 + 0.11 * k)
        reed(c, x, y - 0.02, 0.3 + 0.08 * math.sin(4 * k), 0.05 * math.cos(3 * k))
    words(c, X, 0.2, "half covered")
    # the circle: one plant, seen from a little above, with the water cut open below it
    mx, my, rad = 4.12, 1.36, 0.92
    c.circle((mx, my), rad, color="ink", width=1.0, fill="white", layer=FILL)
    cut = [(mx + rad * math.cos(math.radians(a)), my + rad * math.sin(math.radians(a))) for a in range(170, 371, 5)]
    c.polygon(cut, fill=WET, color=None, layer=FILL)
    c.segment(cut[0], cut[-1], color="water", width=0.8)
    fx, fy = mx - 0.12, my + 0.17
    c.path([(fx + 0.02 + 0.035 * math.sin(k / 6), fy - 0.12 - 0.027 * k) for k in range(31)], color="plastid", width=1.6)
    c.polygon(oval(fx + 0.5, fy + 0.06, 0.2, 0.1, 12), fill=tint("plastid", 0.62), color="plastid", width=1.0)
    c.polygon(oval(fx, fy, 0.44, 0.2, 5), fill=GREEN, color="plastid", width=1.1)
    for b in (-0.07, 0.0, 0.07):
        c.path([(fx + 0.33, fy + 0.02 + 0.3 * b), (fx, fy + b), (fx - 0.3, fy - 0.03 + 0.6 * b)], color="plastid",
               width=0.5)
    c.circle((1.0, 1.35), 0.09, color="ink", width=0.9)
    c.segment((1.09, 1.37), (mx - 0.985 * rad, my + 0.17), color="ink", width=0.6)
    # the names
    c.segment((fx - 0.2, fy + 0.15), (3.62, 2.38), color="muted", width=0.6)
    words(c, 3.6, 2.46, "frond")
    c.segment((fx + 0.54, fy + 0.14), (4.55, 2.38), color="muted", width=0.6)
    words(c, 4.6, 2.46, "daughter frond")
    c.segment((fx + 0.03, fy - 0.72), (4.4, 0.32), color="muted", width=0.6)
    words(c, 4.42, 0.2, "root")
