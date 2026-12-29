"""P1, Chapter 12, fig:p1-12-regrown (section 4). A piece of a leaf and a piece of a stalk of a moss both grow into a leafy moss."""

import numpy as np

from _p1_12 import DIP, DIPS, HAP, HAPS, FAINT, capsule, curve, lead, line, moss_leaf, moss_shoot, nodding, say, sets, thread, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55


def dish(c, x, y, wide, two):
    """A flat dish from the side with a piece and a thread that grows from it."""
    a, b = x - wide / 2, x + wide / 2
    c.polygon([(a + 0.02, y + 0.02), (b - 0.02, y + 0.02), (b - 0.02, y + 0.13), (a + 0.02, y + 0.13)], fill=tint("water", 0.80), color=None)
    c.path([(a, y + 0.32), (a, y), (b, y), (b, y + 0.32)], color="ink", width=1.4)
    fill = DIP if two else HAP
    top = y + 0.17
    thread(c, [(x - 0.10, top), (x + 0.12, top + 0.05), (x + 0.34, top + 0.01), (x + 0.50, top + 0.05)], 0.055, 7, fill=fill)
    thread(c, [(x + 0.14, top + 0.05), (x + 0.20, top + 0.22), (x + 0.34, top + 0.34)], 0.05, 4, fill=fill)
    if two:
        c.polygon(sh.tube(np.array([(x - 0.44, top - 0.01), (x - 0.27, top + 0.01), (x - 0.10, top)]), 0.075), fill="series4", color="ink", width=0.8)
    else:
        moss_leaf(c, (x - 0.46, top), 0, 0.40, 0.17, fill=HAP)


def lens(c, x, y, r, big, two):
    """Cells of a leaf in a lens; big=1.26 makes each edge longer by the cube root of 2."""
    c.circle((x, y), r, fill="white", color="ink", width=1.1)
    ring = np.array(sh.blob(r * 0.985, rough=0, n=72)) + np.array([x, y])
    a = 0.115 * big
    b = a * 0.86
    fill, dot = (DIPS, "series4") if two else (HAPS, "series3")
    for i in range(-5, 6):
        for j in range(-5, 6):
            u, v = x + (i + 0.5 * (j % 2)) * a * 1.02, y + j * b
            cell = [(u + a * 0.5 * p, v + a * q) for p, q in ((0, 0.57), (1, 0.28), (1, -0.28), (0, -0.57), (-1, -0.28), (-1, 0.28))]
            far = max(np.hypot(px - x, py - y) for px, py in cell)
            if far < r * 0.985:
                c.polygon(cell, fill=fill, color="ink", width=0.7)
                c.circle((u, v), 0.024 * big, fill=dot, color=None)
    return ring


@figure("p1-12-regrown", size=(W, H), aspect="equal",
        alt="Two rows with three drawings each. Row a, the control: a leaf of a moss marked n is cut off, a thread grows from the piece in a dish, and a leafy "
            "moss marked n grows on it. Row b: a piece is cut from the stalk marked 2n, a thread grows from the piece in a dish, and a leafy moss marked 2n grows "
            "on it, with larger cells shown in a lens. The two leafy mosses have the same form.")
def regrown(c):
    c.view(0, W, 0, H)
    for k, (letter, two) in enumerate((("(a)", False), ("(b)", True))):
        y = 1.93 - 1.80 * k
        say(c, 0.02, y + 1.40, letter, pos="right")
        x = 0.86
        tip = moss_shoot(c, x, y + 0.22, 0.62, leaf=0.26, rows=6, width=0.5, threads=True)
        nodding(c, tip[0], tip[1] - 0.03, 0.52, side=1, s=0.25, width=1.7)
        moss_shoot(c, x, y + 0.22, 0.62, leaf=0.26, rows=6, width=0.5, threads=False)
        if two:
            for v in (0.98, 1.17):
                c.path([(x - 0.13, y + v), (x + 0.13, y + v)], color="ink", width=0.9, dash="dashed")
            sets(c, x - 0.24, y + 1.08, two=True)
        else:
            c.path([(x + 0.20, y + 0.38), (x + 0.20, y + 0.12)], color="ink", width=0.9, dash="dashed")
            sets(c, x + 0.42, y + 0.66)
        c.arrow((1.44, y + 0.62), (1.74, y + 0.62), color="ink", width=1.4)
        dish(c, 2.40, y + 0.36, 1.16, two)
        say(c, 2.40, y + 0.18, "clean dish")
        c.arrow((3.06, y + 0.62), (3.36, y + 0.62), color="ink", width=1.4)
        fill = DIP if two else HAP
        thread(c, [(3.52, y + 0.22), (3.80, y + 0.24), (4.14, y + 0.21)], 0.05, 7, fill=fill)
        moss_shoot(c, 3.82, y + 0.25, 0.90, leaf=0.36, rows=7, width=0.5, threads=False, fill=fill)
        sets(c, 3.40, y + 1.02, two=two)
        lead(c, (3.98, y + 0.80), (4.40, y + 0.80))
        lens(c, 4.82, y + 0.80, 0.42, 1.26 if two else 1.0, two)
