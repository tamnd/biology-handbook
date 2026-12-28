"""L5, Chapter 10, fig:l5-10-look-alikes (05-how-to-look-at-a-mushroom.md). An invented pair: the same in a photograph, different in the microscope."""

import numpy as np

from _l5_10 import CODE, CLEAR, FAINT, GREY, MID, PALE, SOFT, head, leaf, line, mushroom, oval, put, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.30
XS = [2.10, 4.20]
SPOTS = [(-0.42, 0.13, 25), (-0.10, 0.20, -30), (0.28, 0.14, 60), (-0.26, -0.15, 80), (0.10, -0.12, 10), (0.45, -0.18, -45)]


def photo(c, x, y):
    c.polygon([(x - 0.80, y - 0.72), (x + 0.80, y - 0.72), (x + 0.80, y + 0.72), (x - 0.80, y + 0.72)], fill=CLEAR, color="ink", width=1.2)
    c.polygon([(x - 0.79, y - 0.71), (x + 0.79, y - 0.71), (x + 0.79, y - 0.46), (x - 0.79, y - 0.46)], fill=PALE, color=None)
    for a, b, wide in (((-0.70, -0.52), (-0.34, -0.45), 0.12), ((0.38, -0.55), (0.72, -0.46), 0.12)):
        c.polygon(leaf(np.array(a) + [x, y], np.array(b) + [x, y], wide, 0.02), fill=SOFT, color="ink", width=0.7)
    mushroom(c, put(x + 0.10, y - 0.55, 1.12, -3), fill=GREY, wide=0.10, gills=22)
    mushroom(c, put(x - 0.36, y - 0.53, 0.66, 6), fill=GREY, wide=0.11, gills=16, k=0.8)


def spores(c, x, y, warts):
    c.polygon(oval(x, y, 0.80, 0.50, n=70), fill="white", color="ink", width=2.0)
    for a, b, turn in SPOTS:
        s, t = (0.115, np.radians(turn))
        long, wide = (s, s * 0.60) if not warts else (s * 0.92, s * 0.84)
        p = oval(0, 0, long, wide, n=40)
        rot = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        q = p @ rot.T + [x + a, y + b]
        if warts:
            for i in range(0, 40, 4):
                n = p[i] / np.hypot(*p[i]) @ rot.T
                c.circle(q[i] + n * 0.008, 0.021, fill="accent", color=None)
        c.polygon(q, fill=SOFT if not warts else "accent", color="ink" if not warts else "accent", width=1.0)
        if warts:
            for i in range(4):
                u = np.array([np.cos(1.57 * i + 0.5), np.sin(1.57 * i + 0.5)]) * s * 0.42
                c.circle(np.array([x + a, y + b]) + u, 0.014, fill="white", color=None)


@figure("l5-10-look-alikes", size=(W, H), aspect="equal",
        alt="Two columns, A and B. In the upper row two photographs of small mushrooms with gills, the same in size, shape and colour. In the lower row their "
            "spores as a microscope shows them. The spores of A are smooth ovals. The spores of B are rounder and covered with warts.")
def look_alikes(c):
    c.view(0, W, 0, H)
    for i, x in enumerate(XS):
        head(c, x, H - 0.13, "AB"[i])
        photo(c, x, 2.26)
        spores(c, x, 0.56, warts=i == 1)
    head(c, 0.02, 2.36, "in a", pos="right")
    head(c, 0.02, 2.16, "photograph", pos="right")
    head(c, 0.02, 0.66, "in the", pos="right")
    head(c, 0.02, 0.46, "microscope", pos="right")
    c.path([(0.05, 1.30), (W - 0.05, 1.30)], color="muted", width=0.8)
