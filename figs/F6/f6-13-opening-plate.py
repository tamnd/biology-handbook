"""F6, Chapter 13, fig:f6-13-opening-plate (index.md). A program walks all night, and a cabinet stands beside it."""

import numpy as np

from _f6_13 import DARK, SKIN, WOOD, drawer, oval, rect, tile, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
FLOOR = 0.86
START = "GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCC"      # the first letters of the genome of phage lambda


def sleeper(c):
    """A person who sleeps in a large chair, under a blanket, with the head on the left wing."""
    chair, side = tint("plastid", 0.55), tint("plastid", 0.40)
    for x in (0.28, 1.22):
        c.polygon([(x, 0.42), (x + 0.07, 0.42), (x + 0.09, 0.56), (x - 0.01, 0.56)], fill=DARK, color="ink", width=0.7)
    c.polygon(sh.spline([(0.22, 0.60), (0.16, 1.40), (0.20, 1.95), (0.42, 2.10), (1.02, 2.10), (1.24, 1.95), (1.28, 1.40), (1.24, 0.60)], 8, closed=True), fill=chair, color="ink", width=1.1)
    # the head leans to the left side
    c.polygon(sh.place(oval(0, 0, 0.165, 0.20), (0.62, 1.76), 24), fill=SKIN, color="ink", width=0.9)
    c.polygon(sh.place(sh.spline([(-0.175, -0.05), (-0.18, 0.12), (-0.05, 0.23), (0.12, 0.19), (0.185, 0.02), (0.10, 0.10), (-0.06, 0.11), (-0.14, 0.05)], 6, closed=True), (0.62, 1.76), 24), fill=tint("ink", 0.20), color="ink", width=0.6)
    for d in (-0.07, 0.06):
        eye = sh.place(np.array([(d - 0.032, 0.012), (d, -0.012), (d + 0.032, 0.012)]), (0.62, 1.76), 24)
        c.path(eye, color="ink", width=0.9)
    c.path(sh.place(np.array([(-0.03, -0.105), (0.01, -0.115), (0.04, -0.10)]), (0.62, 1.76), 24), color="ink", width=0.8)
    # the blanket
    cloth = sh.spline([(0.40, 1.50), (0.62, 1.56), (0.94, 1.52), (1.10, 1.28), (1.16, 0.86), (1.22, 0.44), (0.98, 0.36), (0.70, 0.40), (0.42, 0.37), (0.30, 0.52), (0.33, 0.95), (0.32, 1.30)], 8, closed=True)
    c.polygon(cloth, fill=tint("signal", 0.70), color="ink", width=1.0)
    for v in (0.62, 0.86, 1.10, 1.34):
        c.path(sh.spline([(0.36, v), (0.70, v + 0.05), (1.08 + 0.05 * (1.34 - v), v)], 8), color=tint("signal", 0.35), width=1.4)
    for x in (0.54, 0.88):
        c.polygon(sh.spline([(x - 0.10, 0.34), (x - 0.10, 0.46), (x, 0.53), (x + 0.10, 0.46), (x + 0.10, 0.34)], 6, closed=True), fill="white", color="ink", width=0.8)
    # the two arms of the chair, in front of the blanket
    for x in (0.10, 1.16):
        c.rounded_rect(x, 0.52, x + 0.20, 1.20, 0.08, fill=side, color="ink", width=1.0)


@figure("f6-13-opening-plate", size=(W, H), aspect="equal",
        alt="A room at night with the moon in the window. A small lamp lights a desk with a computer whose screen shows an "
            "hourglass. A long ribbon of letters runs from the screen over the desk and down to the floor in folds. A person "
            "sleeps in a chair beside it. On the right stands a cabinet with many small drawers, and one drawer is open "
            "with a card in it.")
def opening_plate(c):
    c.view(0, W, 0, H)
    rect(c, 0, FLOOR, W, H - FLOOR, fill=tint("water", 0.72), color=None)
    rect(c, 0, 0, W, FLOOR, fill=tint("membrane", 0.80), color=None)
    c.segment((0, FLOOR), (W, FLOOR), color=tint("ink", 0.4), width=1.0)
    # the window
    rect(c, 0.42, 2.36, 0.98, 0.98, fill=tint("ink", 0.15), color=DARK, width=4.0)
    c.circle((1.10, 3.02), 0.15, fill=tint("rna", 0.82), color=None)
    for x, y in ((0.58, 3.14), (0.66, 2.62), (0.82, 2.88), (1.27, 2.58), (0.79, 3.20), (1.02, 2.52), (0.56, 2.86)):
        c.circle((x, y), 0.013, fill="white", color=None, n=10)
    c.segment((0.91, 2.36), (0.91, 3.34), color=DARK, width=2.0)
    c.segment((0.42, 2.80), (1.40, 2.80), color=DARK, width=2.0)
    # the light of the lamp
    c.polygon([(3.10, 2.42), (3.36, 2.36), (3.60, 1.62), (2.42, 1.62)], fill=tint("rna", 0.84), color=None)
    # the desk
    for x in (1.66, 3.48):
        rect(c, x, 0.50, 0.10, 1.04, fill=DARK, color="ink", width=0.8)
    rect(c, 1.56, 1.50, 2.12, 0.13, fill=WOOD, color="ink", width=1.1)
    # the computer
    rect(c, 2.02, 1.63, 0.42, 0.05, fill=tint("ink", 0.45), color="ink", width=0.7)
    rect(c, 2.17, 1.66, 0.12, 0.18, fill=tint("ink", 0.45), color="ink", width=0.7)
    c.rounded_rect(1.70, 1.82, 2.76, 2.62, 0.05, fill=tint("ink", 0.30), color="ink", width=1.1)
    rect(c, 1.77, 1.89, 0.92, 0.66, fill="white", color=None)
    glass = [(-0.13, 0.22), (0.13, 0.22), (0.11, 0.12), (0.015, 0.0), (0.11, -0.12), (0.13, -0.22), (-0.13, -0.22), (-0.11, -0.12), (-0.015, 0.0), (-0.11, 0.12)]
    c.polygon([(2.07 + u, 2.22 + v) for u, v in glass], fill=tint("water", 0.88), color="ink", width=1.1)
    c.polygon([(2.07 - 0.075, 2.30), (2.07 + 0.075, 2.30), (2.07, 2.215)], fill=tint("rna", 0.15), color=None)
    c.polygon([(2.07 - 0.115, 2.01), (2.07 + 0.115, 2.01), (2.07, 2.115)], fill=tint("rna", 0.15), color=None)
    for v in (1.98, 2.44):
        c.segment((1.91, v), (2.23, v), color="ink", width=2.2)
    # the lamp
    rect(c, 3.36, 1.63, 0.26, 0.05, fill=DARK, color="ink", width=0.8)
    c.path([(3.49, 1.68), (3.56, 2.10), (3.32, 2.44)], color="ink", width=2.0)
    c.polygon([(3.22, 2.56), (3.42, 2.50), (3.36, 2.34), (3.05, 2.43)], fill=tint("rna", 0.25), color="ink", width=1.0)
    sleeper(c)
    # the ribbon: down over the edge of the desk, then in folds on the floor
    s = 0.165
    x, letters = 2.44, iter(START)
    for i in range(9):
        tile(c, x, 2.05 - i * s, next(letters), s, s)
    y1, y2 = 0.42, 0.13
    c.polygon([(x, 2.05 - 8 * s), (x + s, 2.05 - 8 * s), (x + 1.6 * s, y1 + s), (x + 1.6 * s, y1), (x + 0.3 * s, y1)], fill=tint("ink", 0.86), color=tint("ink", 0.45), width=0.7)
    a = x + 1.6 * s
    for i in range(6):
        tile(c, a + i * s, y1, next(letters), s, s)
    b = a + 6 * s
    c.polygon([(b, y1 + s), (b + 0.17, y1 + 0.5 * s), (b, y2), (b, y2 + s), (b + 0.05, y1 + 0.4 * s), (b, y1)], fill=tint("ink", 0.86), color=tint("ink", 0.45), width=0.7)
    for i in range(14):
        tile(c, b - (i + 1) * s, y2, next(letters), s, s)
    # the cabinet
    rect(c, 3.96, 0.44, 1.22, 2.34, fill=WOOD, color="ink", width=1.3)
    rect(c, 3.90, 2.76, 1.34, 0.09, fill=DARK, color="ink", width=1.0)
    for x in (4.02, 5.04):
        rect(c, x, 0.34, 0.08, 0.10, fill=DARK, color="ink", width=0.8)
    for r in range(8):
        for k in range(4):
            if (r, k) != (4, 1):
                drawer(c, 4.01 + 0.28 * k, 0.49 + 0.28 * r, 0.28, 0.28, k=0.8)
    x, y = 4.29, 1.61
    rect(c, x, y, 0.28, 0.28, fill=tint("ink", 0.35), color="ink", width=0.8)
    rect(c, x + 0.03, y + 0.02, 0.22, 0.44, fill="white", color="ink", width=0.9)
    for i in range(3):
        c.segment((x + 0.065, y + 0.38 - 0.075 * i), (x + 0.215 - 0.03 * i, y + 0.38 - 0.075 * i), color="muted", width=1.0)
    rect(c, x - 0.03, y - 0.13, 0.34, 0.25, fill=tint("membrane", 0.80), color="ink", width=1.1)
    c.circle((x + 0.14, y - 0.005), 0.022, fill="ink", color=None, n=16)
