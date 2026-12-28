"""F12, Chapter 1, fig:f12-01-opening-plate (index.md). One house cut open, with a living thing at work in each room."""

import numpy as np

from _f12_01 import CRUMB, FAINT, GREEN, GREY, OLIVE, PALE, RED, SHADE, bowl, closed, jar, leaves, line, oval, put, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58
GROUND, FLOOR, ATTIC, TOP = 0.78, 1.76, 2.64, 3.50          # the heights of the soil, the upper floor, the attic and the ridge
XL, XR, XM = 0.98, 4.18, 2.58                               # the walls and the wall between the lower rooms
SOIL = tint("membrane", 0.70)


def flower(c, x, y, high):
    """A daisy that stands on y, with roots below."""
    line(c, (x, y), (x + 0.03, y + 0.5 * high), (x, y + high), color="plastid", width=1.8)
    for m, v in ((1, 0.30), (-1, 0.45)):
        c.polygon(closed((x, y + v * high), (x + m * 0.11, y + v * high + 0.10), (x + m * 0.24, y + v * high + 0.09), (x + m * 0.12, y + v * high)), fill=GREEN, color="ink", width=0.6)
    for a in range(0, 360, 36):
        c.polygon(put(x, y + high, 1, a)(oval(0.105, 0, 0.055, 0.028, 20)), fill="white", color="ink", width=0.6)
    c.polygon(oval(x, y + high, 0.06), fill=OLIVE, color="ink", width=0.6)
    for pts in (((0, 0), (0.01, -0.20), (-0.03, -0.42)), ((0, -0.06), (0.10, -0.18), (0.14, -0.32)), ((0, -0.08), (-0.11, -0.17), (-0.17, -0.28)), ((0.0, -0.2), (0.05, -0.30), (0.05, -0.40))):
        line(c, *[(x + u, y + v) for u, v in pts], width=1.0)


def bee(c, x, y):
    q = put(x, y, 0.30, 8)
    for a, b in (((-0.02, 0.10), 60), ((0.10, 0.10), 95)):
        c.polygon(q(put(*a, 1, b)(oval(0.22, 0, 0.23, 0.10, 24))), fill="white", color="ink", width=0.6)
    c.polygon(q(oval(-0.18, 0, 0.32, 0.17)), fill=RED, color="ink", width=0.8)
    for u in (-0.32, -0.18, -0.04):
        c.path(q([(u, -0.155), (u, 0.155)]), width=1.6)
    c.polygon(q(oval(0.24, 0.03, 0.12)), fill="ink", color="ink", width=0.6)
    line(c, *q([(0.32, 0.12), (0.42, 0.22), (0.50, 0.20)]), width=0.7)


def worm(c, pts):
    line(c, *pts, color="ink", width=4.6)
    line(c, *pts, color=RED, width=3.2)


def spider(c, x, y):
    n = 7
    ends = [(x + 0.44 * np.cos(a), y + 0.30 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, n * 2, endpoint=False)]
    for p in ends:
        c.path([(x, y), p], color="muted", width=0.5)
    for s in (0.35, 0.60, 0.85):
        c.path([(x + s * (p[0] - x), y + s * (p[1] - y)) for p in ends] + [(x + s * (ends[0][0] - x), y + s * (ends[0][1] - y))], color="muted", width=0.5)
    for m in (1, -1):
        for a, b in ((0.10, 0.12), (0.13, 0.04), (0.13, -0.05), (0.09, -0.13)):
            line(c, (x, y + b * 0.3), (x + m * a * 0.7, y + b * 0.9 + 0.03), (x + m * a, y + b), width=0.9)
    c.polygon(oval(x, y + 0.045, 0.058, 0.07), fill=RED, color="ink", width=0.8)
    c.polygon(oval(x, y - 0.045, 0.038), fill="ink", color=None)


def sleeper(c, x, y):
    """A bed 1.9 long with its feet on y; a person under a blanket and a cat at the foot."""
    for u in (0.04, 1.86):
        c.path([(x + u, y), (x + u, y + (0.46 if u < 1 else 0.32))], width=2.4)
    c.polygon([(x + 0.04, y + 0.10), (x + 1.86, y + 0.10), (x + 1.86, y + 0.22), (x + 0.04, y + 0.22)], fill=FAINT, color="ink", width=1.0)
    c.polygon(closed((x + 0.07, y + 0.23), (x + 0.10, y + 0.33), (x + 0.32, y + 0.33), (x + 0.40, y + 0.23)), fill="white", color="ink", width=0.9)
    c.polygon(oval(x + 0.29, y + 0.40, 0.095, 0.085), fill=SHADE, color="ink", width=0.9)
    c.polygon(closed((x + 0.20, y + 0.38), (x + 0.20, y + 0.48), (x + 0.32, y + 0.50), (x + 0.36, y + 0.46), (x + 0.26, y + 0.44)), fill="ink", color=None)
    line(c, (x + 0.315, y + 0.405), (x + 0.335, y + 0.395), (x + 0.355, y + 0.405), width=0.8)
    c.polygon(closed((x + 0.40, y + 0.22), (x + 0.42, y + 0.40), (x + 0.62, y + 0.44), (x + 1.00, y + 0.38), (x + 1.40, y + 0.32), (x + 1.80, y + 0.27), (x + 1.82, y + 0.22), (x + 1.1, y + 0.215)),
              fill=PALE, color="ink", width=1.0)
    k = x + 1.58
    c.polygon(oval(k, y + 0.37, 0.19, 0.10), fill=RED, color="ink", width=0.9)
    line(c, (k + 0.17, y + 0.34), (k + 0.05, y + 0.30), (k - 0.10, y + 0.31), width=2.2)
    c.polygon([(k - 0.23, y + 0.46), (k - 0.23, y + 0.555), (k - 0.17, y + 0.50), (k - 0.12, y + 0.50), (k - 0.06, y + 0.55), (k - 0.07, y + 0.45)], fill=RED, color="ink", width=0.8)
    c.polygon(oval(k - 0.15, y + 0.425, 0.095, 0.082), fill=RED, color="ink", width=0.9)
    for u in (-0.19, -0.115):
        line(c, (k + u - 0.018, y + 0.435), (k + u, y + 0.425), (k + u + 0.018, y + 0.435), width=0.8)


def dog(c, x, y):
    """A dog that lies on y, 0.85 long, with its head at the right."""
    line(c, (x - 0.34, y + 0.10), (x - 0.46, y + 0.12), (x - 0.50, y + 0.24), width=3.4)
    c.polygon(closed((x - 0.38, y + 0.02), (x - 0.37, y + 0.20), (x - 0.18, y + 0.30), (x + 0.08, y + 0.28), (x + 0.20, y + 0.20), (x + 0.20, y + 0.02), (x - 0.10, y)), fill=RED, color="ink", width=1.0)
    c.polygon(closed((x + 0.02, y + 0.01), (x + 0.04, y + 0.08), (x + 0.36, y + 0.08), (x + 0.42, y + 0.03), (x + 0.36, y)), fill=RED, color="ink", width=0.9)
    line(c, (x - 0.30, y + 0.03), (x - 0.24, y + 0.14), (x - 0.12, y + 0.12), (x - 0.10, y + 0.03), width=0.9)
    c.polygon(closed((x + 0.10, y + 0.22), (x + 0.14, y + 0.36), (x + 0.27, y + 0.39), (x + 0.35, y + 0.30), (x + 0.49, y + 0.25), (x + 0.48, y + 0.17), (x + 0.32, y + 0.14), (x + 0.16, y + 0.14)),
              fill=RED, color="ink", width=1.0)
    c.polygon(closed((x + 0.15, y + 0.36), (x + 0.22, y + 0.35), (x + 0.21, y + 0.17), (x + 0.13, y + 0.16), (x + 0.10, y + 0.25)), fill="ink", color=None)
    c.polygon(oval(x + 0.47, y + 0.235, 0.028), fill="ink", color=None)
    c.polygon(oval(x + 0.32, y + 0.285, 0.016), fill="ink", color=None)


def plant(c, x, y):
    """A pot plant that stands on y."""
    for a, s in ((58, 0.27), (90, 0.31), (122, 0.27), (24, 0.20), (156, 0.20)):
        q = put(x, y + 0.13, s, a)
        c.polygon(q(closed((0.0, 0.0), (0.45, 0.17), (1.0, 0.0), (0.45, -0.17))), fill=GREEN, color="ink", width=0.7)
    c.polygon([(x - 0.10, y + 0.15), (x - 0.07, y), (x + 0.07, y), (x + 0.10, y + 0.15)], fill=GREY, color="ink", width=0.9)


@figure("f12-01-opening-plate", size=(W, H), aspect="equal",
        alt="A house cut open from the front, with a garden on both sides and soil below. Under the roof a spider hangs in its web. Upstairs a person sleeps in a bed with a cat "
            "at the foot. Downstairs on the left is the kitchen, with a bowl of dough and a jar of pickled greens on the table. Downstairs on the right a dog lies on the floor and "
            "a plant stands on the window sill. In the garden a bee flies to a flower. In the soil are two worms and the roots of the flower.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0.02), (W, 0.02), (W, GROUND), (0, GROUND)], fill=SOIL, color=None)
    c.path([(0, GROUND), (W, GROUND)], color="plastid", width=3.0)
    # the house
    c.polygon([(XL, GROUND), (XL, ATTIC), (XR, ATTIC), (XR, GROUND)], fill="white", color=None)
    c.polygon([(XL - 0.22, ATTIC - 0.06), ((XL + XR) / 2, TOP), (XR + 0.22, ATTIC - 0.06)], fill="white", color=None)
    for p, q, k in (((XL, GROUND), (XL, ATTIC), 4.0), ((XR, GROUND), (XR, ATTIC), 4.0), ((XL, ATTIC), (XR, ATTIC), 2.6), ((XL, FLOOR), (XR, FLOOR), 2.6), ((XM, GROUND), (XM, FLOOR), 2.6),
                    ((XL - 0.04, GROUND), (XR + 0.04, GROUND), 4.0)):
        c.path([p, q], color="ink", width=k)
    c.path([(XL - 0.26, ATTIC - 0.09), ((XL + XR) / 2, TOP), (XR + 0.26, ATTIC - 0.09)], color="ink", width=5.0)
    # under the roof
    spider(c, (XL + XR) / 2, 3.02)
    say(c, 1.80, 2.78, "a web")
    # upstairs
    sleeper(c, 1.63, FLOOR + 0.02)
    say(c, 2.02, 2.46, "sleep")
    say(c, 3.18, 2.46, "a cat")
    # the kitchen
    y = 1.20
    c.path([(XL + 0.16, y), (XM - 0.16, y)], width=2.6)
    for x in (XL + 0.26, XM - 0.26):
        c.path([(x, y), (x, GROUND + 0.03)], width=1.8)
    x = 1.48
    c.polygon(closed((x - 0.21, y + 0.15), (x - 0.17, y + 0.26), (x, y + 0.32), (x + 0.17, y + 0.26), (x + 0.21, y + 0.15), (x, y + 0.08)), fill=CRUMB, color="ink", width=1.0)
    bowl(c, x, y + 0.20, 0.50, 0.19, fill="white")
    c.path([(x - 0.25, y + 0.20), (x + 0.25, y + 0.20)], width=1.2)
    say(c, x, 1.63, "dough")
    x = 2.12
    jar(c, x, y + 0.02, 0.25, 0.32, 0.76, FAINT, 0.8)
    leaves(c, x, y + 0.02, 0.25, 0.32, OLIVE, 0.6)
    say(c, x, 1.63, "pickles")
    # the living room
    dog(c, 3.14, GROUND + 0.03)
    say(c, 2.98, 1.63, "a dog")
    c.polygon([(3.62, 1.12), (4.06, 1.12), (4.06, 1.54), (3.62, 1.54)], fill=FAINT, color="ink", width=1.0)
    c.path([(3.57, 1.12), (4.11, 1.12)], width=2.6)
    plant(c, 3.84, 1.14)
    say(c, 3.80, 1.64, "a plant")
    # the garden
    line(c, (0.38, GROUND), (0.37, 1.10), (0.40, 1.40), width=5.0)
    c.polygon(closed((0.08, 1.50), (0.10, 1.90), (0.38, 2.12), (0.68, 1.92), (0.72, 1.52), (0.42, 1.32)), fill=GREEN, color="ink", width=1.0)
    flower(c, 4.86, GROUND, 0.70)
    bee(c, 4.70, 1.94)
    say(c, 4.86, 2.24, "a bee")
    c.construction((4.80, 1.80), (4.86, 1.64))
    # the soil
    worm(c, ((1.30, 0.36), (1.48, 0.46), (1.66, 0.36), (1.84, 0.44), (1.98, 0.38)))
    worm(c, ((3.02, 0.44), (3.20, 0.34), (3.38, 0.44), (3.56, 0.36)))
    say(c, 2.50, 0.40, "worms")
    say(c, 4.28, 0.40, "roots")
