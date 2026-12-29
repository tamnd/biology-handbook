"""B1, Chapter 14, fig:b1-14-opening-plate (index.md). A ward in Vienna in 1847, with the basin at the door. The room is a guess."""

import math

from _b1_14 import SKIN, box, oval, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
FLOOR = 0.80
COAT = tint("ink", 0.30)
HAIR = tint("ink", 0.25)
WOOD = tint("membrane", 0.45)


def bed(c, x, hair, k):
    """A bed seen from its foot: the head end stands at the wall."""
    a, b = 0.27, 0.36
    top, foot = FLOOR + 0.44, FLOOR - 0.12
    c.rounded_rect(x - a - 0.03, FLOOR - 0.02, x + a + 0.03, top + 0.32, 0.05, fill=WOOD, color="ink", width=0.9)
    c.rounded_rect(x - a + 0.04, top - 0.06, x + a - 0.04, top + 0.20, 0.07, fill="white", color="ink", width=0.8)
    c.polygon(oval(x + k, top + 0.09, 0.115, 0.125), fill=hair, color="ink", width=0.7)
    c.polygon(oval(x + k, top + 0.05, 0.080, 0.095), fill=SKIN, color="ink", width=0.7)
    for m in (-1, 1):
        c.path([(x + k + m * 0.045, top + 0.06), (x + k + m * 0.018, top + 0.06)], color="ink", width=0.8)
    c.path([(x + k - 0.02, top + 0.005), (x + k + 0.02, top + 0.005)], color="ink", width=0.7)
    cover = [(x - a, top - 0.02), (x - 0.12, top + 0.0), (x, top - 0.03), (x + 0.12, top + 0.0), (x + a, top - 0.02), (x + b, foot + 0.24), (x - b, foot + 0.24)]
    c.polygon(cover, fill="white", color="ink", width=1.0)
    c.spline([(x - 0.10, top - 0.08), (x - 0.13, top - 0.20), (x - 0.17, foot + 0.27)], color="muted", width=0.8)
    c.spline([(x + 0.10, top - 0.08), (x + 0.12, top - 0.18), (x + 0.15, foot + 0.27)], color="muted", width=0.8)
    for m in (-1, 1):
        box(c, x + m * (b - 0.03) - 0.03, foot - 0.10, x + m * (b - 0.03) + 0.03, foot + 0.32, fill=WOOD, width=0.8)
    box(c, x - b, foot, x + b, foot + 0.24, fill=WOOD, width=0.9)


def washer(c, x, y):
    """A person in a long dark coat, with both hands in the basin at (x, y)."""
    z = y + 0.30
    c.polygon(sh.spline([(x - 0.25, FLOOR), (x - 0.21, z + 0.10), (x - 0.27, z + 0.42), (x - 0.10, z + 0.55), (x + 0.10, z + 0.55), (x + 0.27, z + 0.42),
                         (x + 0.21, z + 0.10), (x + 0.25, FLOOR)], 8), fill=COAT, color="ink", width=0.9)
    c.polygon([(x - 0.07, z + 0.56), (x + 0.07, z + 0.56), (x, z + 0.34)], fill="white", color="ink", width=0.7)
    c.polygon(oval(x, z + 0.74, 0.135, 0.165), fill=HAIR, color="ink", width=0.7)
    c.polygon(oval(x, z + 0.70, 0.105, 0.135), fill=SKIN, color="ink", width=0.7)
    for m in (-1, 1):
        c.path([(x + m * 0.058, z + 0.755), (x + m * 0.042, z + 0.765), (x + m * 0.024, z + 0.760)], color="ink", width=0.7)
        c.circle((x + m * 0.040, z + 0.725), 0.010, fill="ink", color=None)
        arm = sh.tube(sh.spline([(x + m * 0.23, z + 0.42), (x + m * 0.29, z + 0.16), (x + m * 0.16, z + 0.01)], 8), 0.12)
        c.polygon(arm, fill=tint("ink", 0.38), color="ink", width=0.8)
        c.polygon(oval(x + m * 0.12, z - 0.07, 0.045, 0.075, angle=m * 25), fill=SKIN, color="ink", width=0.7)
    c.spline([(x - 0.028, z + 0.637), (x, z + 0.630), (x + 0.028, z + 0.637)], color="ink", width=0.8)


@figure("b1-14-opening-plate", size=(W, H), aspect="equal",
        alt="A long hospital room in Vienna in the summer of 1847. On the left is an open door. Beside it stands a small table with a wide basin of pale liquid, a brush and "
            "a towel. A person stands at the basin. Along the wall on the right are three beds with white covers, and a person lies in each. A tall window is in the wall "
            "behind the beds, and a clock above the door shows four.")
def plate(c):
    c.view(0, W, 0, H)
    box(c, 0.03, FLOOR, W - 0.03, H - 0.03, fill=tint("membrane", 0.90), color=None)
    box(c, 0.03, 0.03, W - 0.03, FLOOR, fill=tint("membrane", 0.74), color=None)
    for k in range(9):
        u = 0.30 + 0.62 * k
        v = W / 2 + (u - W / 2) * 1.35
        c.path([(u, FLOOR), (min(max(v, 0.03), W - 0.03), 0.03 if 0.03 <= v <= W - 0.03 else FLOOR - 0.77 * abs((min(max(v, 0.03), W - 0.03) - u) / (v - u)))],
               color=tint("membrane", 0.55), width=0.7)
    c.path([(0.03, FLOOR), (W - 0.03, FLOOR)], color="ink", width=1.0)
    # the door: the opening, and the leaf that stands into the room
    box(c, 0.36, FLOOR, 1.02, 2.42, fill=tint("ink", 0.62), width=1.1)
    c.polygon([(0.36, FLOOR), (0.10, FLOOR - 0.16), (0.10, 2.52), (0.36, 2.42)], fill=WOOD, color="ink", width=1.0)
    c.circle((0.15, 1.56), 0.022, fill="white", color="ink", width=0.6)
    # the clock at four
    c.circle((0.69, 2.76), 0.20, fill="white", color="ink", width=1.2)
    for k in range(12):
        t = math.radians(30 * k)
        c.path([(0.69 + 0.165 * math.sin(t), 2.76 + 0.165 * math.cos(t)), (0.69 + 0.185 * math.sin(t), 2.76 + 0.185 * math.cos(t))], color="ink", width=0.7)
    c.path([(0.69, 2.76), (0.69, 2.91)], color="ink", width=1.0)
    c.path([(0.69, 2.76), (0.69 + 0.10 * math.sin(math.radians(120)), 2.76 + 0.10 * math.cos(math.radians(120)))], color="ink", width=1.6)
    # the window
    x0, x1, y0, y1 = 3.42, 4.14, 1.78, 3.02
    box(c, x0, y0, x1, y1, fill=tint("water", 0.86), width=1.2)
    c.path([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], color="ink", width=1.0)
    for k in (1, 2):
        v = y0 + (y1 - y0) * k / 3
        c.path([(x0, v), (x1, v)], color="ink", width=0.8)
    box(c, x0 - 0.06, y0 - 0.06, x1 + 0.06, y0, width=0.9)
    # the person, then the table with the basin before them
    x, top = 1.78, 1.42
    washer(c, x, top)
    box(c, x - 0.52, top - 0.07, x + 0.52, top, fill=WOOD, width=1.0)
    for m in (-1, 1):
        box(c, x + m * 0.45 - 0.03, FLOOR - 0.22, x + m * 0.45 + 0.03, top - 0.07, fill=WOOD, width=0.8)
    a = 0.31
    c.polygon([(x - a, top + 0.19), (x - 0.6 * a, top), (x + 0.6 * a, top), (x + a, top + 0.19)], fill="white", color="ink", width=1.1)
    c.polygon(oval(x, top + 0.19, a, 0.045), fill="white", color="ink", width=1.0)
    c.polygon(oval(x, top + 0.185, 0.26, 0.030), fill=tint("plastid", 0.70), color=None)
    c.polygon(oval(x - 0.12, top + 0.200, 0.045, 0.030), fill=SKIN, color="ink", width=0.6)
    c.polygon(oval(x + 0.12, top + 0.200, 0.045, 0.030), fill=SKIN, color="ink", width=0.6)
    # the brush and the towel
    c.rounded_rect(x - 0.50, top + 0.045, x - 0.32, top + 0.08, 0.015, fill=WOOD, color="ink", width=0.7)
    for k in range(6):
        c.path([(x - 0.485 + 0.03 * k, top + 0.045), (x - 0.485 + 0.03 * k, top + 0.004)], color="ink", width=0.7)
    c.polygon([(x + 0.32, top + 0.01), (x + 0.50, top + 0.01), (x + 0.49, top - 0.34), (x + 0.33, top - 0.34)], fill="white", color="ink", width=0.8)
    for v in (0.27, 0.30):
        c.path([(x + 0.335, top - v), (x + 0.488, top - v)], color="water", width=0.8)
    for u, hair, k in ((2.88, HAIR, 0.0), (3.78, tint("membrane", 0.25), -0.03), (4.68, tint("ink", 0.45), 0.03)):
        bed(c, u, hair, k)
    box(c, 0.03, 0.03, W - 0.03, H - 0.03, fill=None, width=1.2)
