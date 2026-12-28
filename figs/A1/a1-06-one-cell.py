"""A1, Chapter 6, fig:a1-06-one-cell (04-a-body-from-one-cell.md). The rescue of a worm without dividing cells by one transplanted cell."""

import math

from _a1_06 import PALE, flat_outline, half_line, oval, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 0.98
CW = W / PANELS
S = 1.22
NEW = tint("accent", 0.25)
# without a head: the front end has shrunk to a blunt stump
STUMP = [(-0.50, 0), (-0.38, 0.075), (-0.05, 0.11), (0.18, 0.09), (0.31, 0.055), (0.35, 0), (0.31, -0.055), (0.18, -0.09), (-0.05, -0.11), (-0.38, -0.075)]


@figure("a1-06-one-cell", size=(W, H), aspect="equal",
        alt="Four outlines of a flatworm in a row, each with its head to the left. Panel a: a pale worm with one coloured dot in the tail. Panel b: a small group of eight "
            "coloured dots in the tail. Panel c: the rear half is filled with colour, and the front end is shrunken and has no eyes. Panel d: the whole worm is coloured "
            "and has a head with two eyes.")
def one_cell(c):
    c.view(0, W, 0, H)
    names = ("(a)~one cell", "(b)~a colony", "(c)~it spreads", "(d)~a new worm")
    for k, name in enumerate(names):
        x, y = CW * (k + 0.5), 0.36
        q = put(x, y, S, flip=True)
        say(c, x, H - 0.12, name)
        full = flat_outline()
        if k == 2:
            o = sh.spline(STUMP, 10, closed=True)
            c.polygon(q(o), fill=PALE, color=None)
            rear = half_line(o * (-1, 1), 0.02) * (-1, 1)
            c.polygon(q(rear), fill=NEW, color=None)
            c.polygon(q(o), color="ink", width=0.9)
        else:
            c.polygon(q(full), fill=NEW if k == 3 else PALE, color="ink", width=0.9)
        if k in (0, 1, 3):
            for m in (1, -1):
                c.circle(q([(0.39, m * 0.036)])[0], 0.024, fill="white" if k == 3 else "ink", color=None, n=24)
        if k == 0:
            c.polygon(oval(*q([(-0.30, 0)])[0], 0.030, n=24), fill="accent", color=None)
        if k == 1:
            for j in range(8):
                r, a = (0.0, 0.0) if j == 0 else (0.050, 2 * math.pi * j / 7)
                c.polygon(oval(*q([(-0.29 + 1.25 * r * math.cos(a), r * math.sin(a))])[0], 0.026, n=24), fill="accent", color=None)
