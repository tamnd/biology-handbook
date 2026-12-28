"""L5, Chapter 6, fig:l5-06-opening (index.md). A street tree and its fruit. The tree and the fruit follow the descriptions of
Dipterocarpus alatus and of its genus in PROSEA (refs proseadipterocarpus, proseadipterocarpusgenus)."""

import numpy as np

from _l5_06 import BLUE, BROWN, CODE, RED, dome, narrow, person, two_wings, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
G = 0.62        # the height of the pavement


def house(c, x0, x1, top, floors, wall, roof):
    c.polygon([(x0, G), (x1, G), (x1, top), (x0, top)], fill=wall, color="ink", width=0.8)
    c.polygon([(x0 - 0.05, top), (x1 + 0.05, top), (x1 - 0.12, top + 0.22), (x0 + 0.12, top + 0.22)], fill=roof, color="ink", width=0.8)
    step = (top - G) / floors
    for f in range(floors):
        n = max(int((x1 - x0) / 0.42), 1)
        for k in range(n):
            x = x0 + (x1 - x0) * (k + 0.5) / n
            y = G + step * (f + 0.38)
            c.polygon([(x - 0.09, y), (x + 0.09, y), (x + 0.09, y + 0.3), (x - 0.09, y + 0.3)], fill=tint(BLUE, 0.72), color="ink", width=0.6)
            c.segment((x, y), (x, y + 0.3), color="ink", width=0.5)


@figure("l5-06-opening", size=(W, H), aspect="equal",
        alt="A street from the side. In the middle a tall tree with a straight grey trunk and a narrow open crown. Behind it a wall and two houses,"
            " in front of the wall a person. A smaller tree with a round dense crown farther along. Two fruits with two long wings are falling."
            " A round window shows one such fruit large.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, G), (W, G), (W, H), (0, H)], fill=tint(BLUE, 0.88), color=None)
    house(c, 0.10, 1.25, 1.95, 2, tint(BROWN, 0.85), tint(RED, 0.45))
    house(c, 2.72, 3.75, 1.75, 2, tint("ink", 0.88), tint(RED, 0.55))
    c.polygon([(0, G), (W, G), (W, G + 0.38), (0, G + 0.38)], fill=tint(BROWN, 0.72), color="ink", width=0.8)
    for k in range(1, 3):
        c.segment((0, G + 0.38 * k / 3), (W, G + 0.38 * k / 3), color=tint(BROWN, 0.35), width=0.5)
    for k in range(18):
        for r in range(3):
            x = 0.3 * k + (0.15 if r % 2 else 0)
            c.segment((x, G + 0.38 * r / 3), (x, G + 0.38 * (r + 1) / 3), color=tint(BROWN, 0.35), width=0.5)
    c.polygon([(0, 0.30), (W, 0.30), (W, G), (0, G)], fill=tint("ink", 0.84), color=None)
    c.polygon([(0, 0), (W, 0), (W, 0.30), (0, 0.30)], fill=tint("ink", 0.62), color=None)
    c.segment((0, G), (W, G), color="ink", width=0.7)
    c.segment((0, 0.30), (W, 0.30), color="ink", width=1.0)
    for k in range(1, 12):
        c.segment((0.47 * k, 0.30), (0.47 * k + 0.1, G), color=tint("ink", 0.62), width=0.5)
    dome(c, 0.62, 0.50, 1.35, "small", wide=0.40)
    narrow(c, 2.05, 0.46, 2.84, "tall", wide=0.21)
    person(c, 1.42, 0.50, 0.34)
    two_wings(c, 1.02, 2.42, 0.17, angle=28, veins=False)
    two_wings(c, 2.86, 2.18, 0.17, angle=-24, veins=False)
    x, y, r = 4.38, 1.08, 0.86
    c.circle((x, y), r, color="ink", fill=tint("ink", 0.86), width=1.4, n=90)
    for a, b, p, q in ((-0.80, -0.32, 0.80, -0.32), (-0.77, 0.38, 0.77, 0.38), (-0.35, -0.785, -0.35, -0.32), (0.25, -0.32, 0.25, 0.38), (-0.25, 0.38, -0.25, 0.82)):
        c.segment((x + a, y + b), (x + p, y + q), color=tint("ink", 0.62), width=0.8)
    two_wings(c, x + 0.42, y - 0.36, 1.30, angle=48)
    two_wings(c, 2.62, 0.42, 0.17, angle=70, veins=False)
    c.path([(2.70, 0.47), (3.52, 0.94)], color="ink", width=0.8)
