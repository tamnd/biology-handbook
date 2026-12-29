"""E4, Chapter 9, fig:e4-09-arbuscule. A stalk of Aglaophyton in section, and one cell with the small tree of a fungus.

Redrawn after the descriptions of Remy and others (1994) and Kerp (2018): a stalk up to 6 mm thick, a dark ring of cells
in the outer tissue, and in each of these cells a trunk that forks again and again. The cell is schematic."""
import math
import random

from _e4_09 import GREEN, arbuscule, smooth, w

from bhb.figlib import figure, tint

W, H = w(1), 2.55


@figure("e4-09-arbuscule", size=(W, H), aspect="equal",
        alt="On the left a round section through a stalk five millimetres wide shows a green edge, pale outer tissue, a dark ring of cells, "
            "pale inner tissue and a small strand in the middle. A bar shows one millimetre. Two lines lead from one cell "
            "of the ring to a large cell on the right. In this cell a brown thread of a fungus has come through the wall, and "
            "from it grows a little tree that forks into finer and finer twigs.")
def arb(c):
    c.view(0, W, 0, H)
    mm = 0.40
    x, y, R = 1.18, 1.38, 2.5 * 0.40
    rng = random.Random(8)
    c.circle((x, y), R, color=GREEN, width=2.0, fill=tint(GREEN, 0.86))
    sel = None
    for ring, r, dark in ((0.925, 0.036, 0), (0.845, 0.038, 0), (0.760, 0.041, 1), (0.670, 0.041, 1), (0.575, 0.046, 0),
                          (0.472, 0.050, 0), (0.363, 0.050, 0), (0.258, 0.048, 0)):
        n = int(2 * math.pi * ring / (2 * r + 0.012))
        for i in range(n):
            t = 2 * math.pi * i / n
            p = (x + R * ring * math.cos(t), y + R * ring * math.sin(t))
            if dark and sel is None and ring > 0.7:
                sel = p
            c.circle(p, r * R, color="rna" if dark else GREEN, width=0.4, fill=tint("rna", 0.30) if dark else "white", n=20)
    c.circle((x, y), 0.17 * R, color=GREEN, width=0.6, fill=tint(GREEN, 0.35))
    c.segment((x - mm / 2, 0.20), (x + mm / 2, 0.20), color="ink", width=1.6)
    c.text((x + mm / 2 + 0.06, 0.20), "1 mm", pos="right")
    X0, Y0, X1, Y1 = 2.98, 0.34, 4.62, 2.30
    c.circle(sel, 0.055, color="ink", width=0.9)
    c.segment((sel[0] + 0.02, sel[1] + 0.05), (X0, Y1 - 0.12), color="ink", width=0.5)
    c.segment((sel[0] + 0.02, sel[1] - 0.05), (X0, Y0 + 0.12), color="ink", width=0.5)
    c.rounded_rect(X0, Y0, X1, Y1, 0.16, color=GREEN, width=2.4, fill=tint(GREEN, 0.90))
    c.spline([(X0 + 0.16, Y0 + 0.30), (X0 + 0.30, Y0 + 0.14), (X0 + 0.50, Y0 + 0.24), (X0 + 0.36, Y0 + 0.44)], color="dna",
             width=0.8, closed=True, fill=tint("dna", 0.7))
    base = (3.86, 0.72)
    c.path(smooth([(5.06, 0.12), (4.90, 0.36), (4.82, 0.90), (4.88, 1.50), (4.82, 2.40)]), color="rna", width=3.2)
    c.path(smooth([(4.86, 0.52), (4.64, 0.56), (4.30, 0.52), (4.00, 0.54), base]), color="rna", width=2.8)
    arbuscule(c, *base, 90, 0.31, 7, 2.8, rng=random.Random(12))
    c.text((3.80, 0.16), "cell with arbuscule", pos="center")
