"""B1, Chapter 11, fig:b1-11-mound (06-spirals-gliders-and-hunters.md). Hungry Myxococcus cells: a thin swarm, streams, a pile, a mound with spores."""

import math

import numpy as np

from _b1_11 import GREY, SOIL, number, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 1.95
P = W / 4
G = 0.46
PANELS = 4
FILL = tint("signal", 0.62)
NAMES = ["a thin swarm", "streams", "a pile", "a mound"]


@figure("b1-11-mound", size=(W, H), aspect="equal",
        alt="A strip of four panels, seen from the side on a flat surface. Panel 1: single rods lie scattered. Panel 2: rods lie in two streams that point to the middle. Panel 3: a low heap of rods. "
            "Panel 4: a high round mound filled with small round spores, with a few rods left on the ground beside it.")
def mound(c):
    c.view(0, W, 0, H)
    L, D = 0.17, 0.045
    for k in range(4):
        a, b = P * k + 0.03, P * (k + 1) - 0.03
        x = (a + b) / 2
        rs = np.random.RandomState(20 + k)
        c.polygon([(a, 0.30), (b, 0.30), (b, G), (a, G)], fill=SOIL, color=None)
        c.segment((a, G), (b, G), color="ink", width=1.0)
        number(c, a + 0.13, H - 0.14, k + 1)
        say(c, x, 0.12, NAMES[k])
        if k == 0:
            for u in (0.14, 0.44, 0.71, 1.04):
                rod(c, a + u, G + 0.03, L, D, rs.uniform(-4, 4), fill=FILL, width=0.7)
        elif k == 1:
            for s in (-1, 1):
                for i in range(3):
                    for j in range(2 if i else 3):
                        rod(c, x + s * (0.13 + 0.185 * i - 0.02 * j), G + 0.03 + 0.055 * j, L, D, rs.uniform(-3, 3), fill=FILL, width=0.7)
                c.arrow((x + s * 0.56, G + 0.27), (x + s * 0.24, G + 0.27), color="accent", width=1.4)
        elif k == 2:
            for j, n in enumerate((6, 5, 4, 3, 2)):
                for i in range(n):
                    rod(c, x + (i - (n - 1) / 2) * 0.185, G + 0.03 + 0.058 * j, L, D, rs.uniform(-9, 9), fill=FILL, width=0.7)
        else:
            t = np.linspace(-0.35, math.pi + 0.35, 50)
            r, cy = 0.45, G + 0.40
            edge = np.stack([x + r * 0.95 * np.cos(t), cy + r * 1.02 * np.sin(t)], axis=1)
            edge = np.vstack([[(x + 0.30, G)], edge, [(x - 0.30, G)]])
            c.polygon(sh.spline(edge, 3, closed=False), fill=tint("signal", 0.86), color="ink", width=1.0)
            step = 0.098
            for j in range(12):
                for i in range(-6, 7):
                    px, py = x + (i + 0.5 * (j % 2)) * step + rs.uniform(-0.008, 0.008), G + 0.065 + j * step * 0.87
                    lim = 0.40 if py > cy - 0.12 else 0.27 + 0.45 * (py - G)
                    if math.hypot(px - x, (py - cy) if py > cy else 0) < lim - 0.02 and py < cy + 0.40:
                        c.circle((px, py), 0.040, fill="white", color="ink", width=0.7)
            for u in (-0.53, 0.53):
                rod(c, x + u, G + 0.03, L, D, 0, fill=FILL, width=0.7)
