"""F12, Chapter 11, fig:f12-11-opening-plate (index.md). One room of the house at three in the afternoon."""

import numpy as np

from _f12_11 import DARK, FAINT, GREY, PALE, RED, SHADE, SOFT, baby, clock, closed, cup, ear, face, limb, line, oval, put, sun, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
FLOOR = 0.52


def room(c):
    c.polygon([(0.03, FLOOR), (W - 0.03, FLOOR), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=FAINT, color=None)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, FLOOR), (0.03, FLOOR)], fill=PALE, color=None)
    c.segment((0.03, FLOOR), (W - 0.03, FLOOR), color="ink", width=1.0)
    # the light of the window on the wall and the floor
    c.polygon([(0.46, 1.72), (1.52, 1.72), (3.30, 0.16), (1.86, 0.16)], fill=SHADE, color=None)
    # the window, with the sun, a hill and two curtains
    c.polygon([(0.42, 1.68), (1.56, 1.68), (1.56, 3.10), (0.42, 3.10)], fill="white", color="ink", width=1.6)
    c.spline([(0.44, 1.98), (0.72, 2.10), (1.02, 2.00), (1.30, 2.12), (1.54, 2.05)], color="ink", width=0.8)
    sun(c, 1.17, 2.74, 0.11)
    c.segment((0.99, 1.68), (0.99, 3.10), color="ink", width=1.2)
    c.segment((0.42, 2.42), (1.56, 2.42), color="ink", width=1.2)
    c.segment((0.34, 1.66), (1.64, 1.66), color="ink", width=2.6)
    for m, x in ((1, 0.36), (-1, 1.62)):
        c.polygon([(x, 3.16), (x + m * 0.24, 3.16), (x + m * 0.19, 2.60), (x + m * 0.10, 2.20), (x + m * 0.12, 1.76), (x - m * 0.06, 1.76)], fill=RED, color="ink", width=0.9)
        for d in (0.07, 0.14):
            c.path([(x + m * d, 3.14), (x + m * d * 0.75, 2.50), (x + m * d * 0.45, 1.80)], color="ink", width=0.5)
    c.segment((0.24, 3.17), (1.74, 3.17), color="ink", width=2.0)
    clock(c, 2.52, 2.86, 0.27, 3, 0, 1.1)


def cot(c):
    x0, x1, y0 = 0.16, 1.40, FLOOR - 0.24
    c.polygon([(x0 + 0.04, y0 + 0.28), (x1 - 0.04, y0 + 0.28), (x1 - 0.04, y0 + 0.40), (x0 + 0.04, y0 + 0.40)], fill="white", color="ink", width=0.9)
    baby(c, put(0.70, y0 + 0.40, 0.72))
    for x in np.linspace(x0 + 0.16, x1 - 0.16, 7):
        c.segment((x, y0 + 0.24), (x, y0 + 0.86), color="ink", width=0.9)
    for y in (y0 + 0.24, y0 + 0.88):
        c.polygon([(x0, y - 0.03), (x1, y - 0.03), (x1, y + 0.03), (x0, y + 0.03)], fill=SOFT, color="ink", width=0.8)
    for x in (x0, x1):
        c.polygon([(x - 0.035, y0), (x + 0.035, y0), (x + 0.035, y0 + 1.02), (x - 0.035, y0 + 1.02)], fill=SOFT, color="ink", width=0.8)


def woman(c):
    """She sits at the table and looks to the right; the hand holds the head."""
    y0 = FLOOR - 0.26
    # the chair
    c.segment((1.80, y0), (1.80, y0 + 1.36), color="ink", width=2.4)
    c.segment((2.22, y0), (2.22, y0 + 0.62), color="ink", width=2.4)
    c.polygon([(1.77, y0 + 0.60), (2.26, y0 + 0.60), (2.26, y0 + 0.67), (1.77, y0 + 0.67)], fill=SOFT, color="ink", width=0.9)
    # the legs under the table
    limb(c, [(1.98, y0 + 0.78), (2.24, y0 + 0.80), (2.46, y0 + 0.76), (2.52, y0 + 0.60), (2.48, y0 + 0.10)], 0.20, fill=GREY)
    c.polygon(closed((2.39, y0), (2.39, y0 + 0.11), (2.52, y0 + 0.11), (2.68, y0 + 0.05), (2.68, y0)), fill=DARK, color="ink", width=0.8)
    q = put(2.45, y0 + 1.70, 0.62, -14, True)
    face(c, q, "shut")
    c.polygon(q(closed((-0.40, 0.22), (-0.28, 0.45), (-0.04, 0.55), (0.22, 0.51), (0.42, 0.33), (0.47, 0.08), (0.42, -0.16), (0.26, -0.20), (0.18, -0.02), (0.02, 0.10), (-0.10, 0.24), (-0.28, 0.26),
                       n=6)), fill=DARK, color="ink", width=0.8)
    c.polygon(q(oval(0.52, -0.02, 0.17, 0.16)), fill=DARK, color="ink", width=0.8)
    # the body leans to the table
    c.polygon(closed((1.86, y0 + 0.70), (1.85, y0 + 0.98), (1.96, y0 + 1.28), (2.14, y0 + 1.42), (2.32, y0 + 1.39), (2.45, y0 + 1.35), (2.40, y0 + 1.14), (2.18, y0 + 0.90), (2.17, y0 + 0.70)), fill=RED, color="ink", width=1.0)


def table(c):
    y0 = FLOOR - 0.26
    c.polygon([(2.36, y0 + 0.96), (3.44, y0 + 0.96), (3.44, y0 + 1.03), (2.36, y0 + 1.03)], fill=SOFT, color="ink", width=0.9)
    c.segment((3.34, y0), (3.34, y0 + 0.95), color="ink", width=2.8)
    c.segment((2.80, y0), (2.80, y0 + 0.95), color="ink", width=2.8)
    # the cup
    cup(c, 3.18, y0 + 1.03, 1.05)
    # the upper arm lies on the table, the lower arm goes up to the cheek
    limb(c, [(2.18, y0 + 1.27), (2.40, y0 + 1.16), (2.72, y0 + 1.10)], 0.15, fill=RED)
    limb(c, [(2.74, y0 + 1.10), (2.72, y0 + 1.28), (2.66, y0 + 1.44)], 0.13, fill=RED)
    c.polygon(closed((2.60, y0 + 1.43), (2.55, y0 + 1.55), (2.58, y0 + 1.66), (2.66, y0 + 1.64), (2.73, y0 + 1.52), (2.71, y0 + 1.43)), fill="white", color="ink", width=0.9)


def man(c):
    """He sleeps in the armchair and looks to the left; the newspaper lies on his knees."""
    y0 = FLOOR - 0.34
    # the back and the seat of the chair
    c.polygon(closed((4.62, y0 + 0.12), (4.62, y0 + 0.80), (4.74, y0 + 1.50), (4.84, y0 + 1.72), (5.02, y0 + 1.72), (5.12, y0 + 1.55), (5.08, y0 + 0.80), (5.10, y0 + 0.12)), fill=GREY, color="ink", width=1.0)
    c.polygon([(4.02, y0 + 0.12), (4.80, y0 + 0.12), (4.80, y0 + 0.56), (4.02, y0 + 0.56)], fill=GREY, color="ink", width=1.0)
    # legs
    limb(c, [(4.60, y0 + 0.70), (4.28, y0 + 0.72), (4.02, y0 + 0.66), (3.90, y0 + 0.46), (3.78, y0 + 0.08)], 0.21, fill=SOFT)
    c.polygon(closed((3.88, y0 - 0.02), (3.88, y0 + 0.10), (3.75, y0 + 0.10), (3.58, y0 + 0.04), (3.58, y0 - 0.02)), fill=DARK, color="ink", width=0.8)
    q = put(4.66, y0 + 1.60, 0.62, -16)
    face(c, q, "shut")
    ear(c, q)
    line(c, *q([(-0.44, -0.16), (-0.37, -0.145), (-0.27, -0.19)]), width=2.8, color="muted")
    line(c, *q([(0.08, 0.20), (0.22, 0.27), (0.36, 0.17), (0.40, 0.02), (0.35, -0.12), (0.26, -0.15)]), width=2.0, color="muted")
    # body, a little back
    c.polygon(closed((4.42, y0 + 0.62), (4.42, y0 + 0.92), (4.46, y0 + 1.22), (4.60, y0 + 1.27), (4.76, y0 + 1.27), (4.86, y0 + 1.20), (4.88, y0 + 1.00), (4.84, y0 + 0.62)), fill="white", color="ink", width=1.0)
    # the newspaper over the knees
    c.polygon([(3.92, y0 + 0.62), (3.96, y0 + 0.84), (4.20, y0 + 0.88), (4.44, y0 + 0.84), (4.46, y0 + 0.66), (4.20, y0 + 0.70)], fill="white", color="ink", width=0.9)
    for d in (0.05, 0.10):
        c.path([(3.97, y0 + 0.83 - d), (4.19, y0 + 0.87 - d), (4.42, y0 + 0.83 - d)], color="muted", width=0.7)
    # the arm of the man on the arm of the chair, and the side of the chair
    c.polygon(closed((4.06, y0 + 0.12), (4.04, y0 + 0.50), (4.10, y0 + 0.64), (4.30, y0 + 0.66), (4.86, y0 + 0.66), (4.92, y0 + 0.50), (4.92, y0 + 0.12)), fill=GREY, color="ink", width=1.0)
    limb(c, [(4.66, y0 + 1.16), (4.72, y0 + 0.92), (4.62, y0 + 0.76), (4.30, y0 + 0.73)], 0.14, fill="white")
    c.polygon(oval(4.22, y0 + 0.73, 0.075, 0.055), fill="white", color="ink", width=0.9)
    for x in (4.10, 4.98):
        c.polygon([(x - 0.04, y0 + 0.12), (x + 0.04, y0 + 0.12), (x + 0.025, y0), (x - 0.025, y0)], fill=DARK, color="ink", width=0.7)


@figure("f12-11-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a room with a window and a clock that shows three. A woman sits at a table with her head on her hand and her eyes closed, a cup in front of her. "
            "An old man sleeps in an armchair. A baby sleeps in a cot. Sun falls through the window.")
def plate(c):
    c.view(0, W, 0, H)
    room(c)
    cot(c)
    woman(c)
    table(c)
    man(c)
    # a picture on the wall
    c.polygon([(3.40, 2.50), (4.02, 2.50), (4.02, 2.98), (3.40, 2.98)], fill="white", color="ink", width=1.2)
    c.polygon(sh.spline([(3.44, 2.55), (3.56, 2.74), (3.68, 2.62), (3.82, 2.82), (3.98, 2.55)], 8), fill=PALE, color="ink", width=0.7)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=None, color="ink", width=1.2)
