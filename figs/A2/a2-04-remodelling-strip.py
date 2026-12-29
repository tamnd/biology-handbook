"""A2, Chapter 4, fig:a2-04-remodelling-strip (section 3). A small piece of bone is replaced, in four steps."""

import numpy as np

from _a2_04 import BONE, GREY, SHADE, cell, lead, osteocyte, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.5
T = 0.66
PIT = sh.spline([(-0.80, T), (-0.70, 0.50), (-0.42, 0.33), (0.0, 0.29), (0.42, 0.33), (0.70, 0.50), (0.80, T)], 12)
OLD = [(-1.02, 0.42, 0.1), (-0.95, 0.15, -0.1), (-0.32, 0.13, 0.05), (0.32, 0.14, 0.0), (0.98, 0.17, 0.1), (1.03, 0.45, -0.1)]
FILL = [(-0.32, 0.45, 0.05), (0.24, 0.43, -0.05)]


def bone(c, more=()):
    c.polygon([(-1.25, 0), (1.25, 0), (1.25, T), (-1.25, T)], fill=BONE, color="ink", width=0.7)
    for x, y, a in (*OLD, *more):
        osteocyte(c, x, y, 0.055, a)


def cover(c, x0, x1, n):
    """A row of flat quiet cells on the surface."""
    for x in np.linspace(x0, x1, n + 1)[:-1]:
        d = (x1 - x0) / n
        cell(c, x + d / 2, T + 0.035, d / 2 - 0.012, 0.028, nucleus=0.35)


@figure("a2-04-remodelling-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="A strip of four panels, each with a block of bone in section and its surface on top. Panel a, rest: a flat cover of thin cells, old bone with small "
            "dark cells and one crack. Panel b, dig: a large cell with five nuclei sits in a pit where the crack was. Panel c, fill: the pit is half full of new "
            "bone, and a row of eight box-shaped cells covers it. Panel d, rest again: the pit is full of new bone with a line around it and two small dark cells "
            "in it, and the flat cover is back.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.25, 1.25, 0, 1.28)
    bone(a, [(0.45, 0.45, 0.05), (-0.45, 0.42, 0.0)])
    cover(a, -1.25, 1.25, 8)
    a.path([(0.02, T), (-0.05, 0.56), (0.03, 0.50), (-0.03, 0.41), (0.03, 0.36)], color="ink", width=1.4)
    say(a, -0.75, 1.08, "flat cover")
    lead(a, (-0.75, 0.98), (-0.72, T + 0.05))
    say(a, 0.40, 1.08, "crack")
    lead(a, (0.34, 0.98), (0.03, T - 0.08))
    a.caption = "rest"

    bone(b)
    b.polygon(np.vstack([PIT, [(0.80, T + 0.02), (-0.80, T + 0.02)]]), fill="white", color=None)
    b.path(PIT, color="ink", width=0.8)
    cover(b, -1.25, -0.80, 2)
    cover(b, 0.80, 1.25, 2)
    body = sh.spline([(-0.62, 0.50), (-0.46, 0.385), (0.0, 0.33), (0.46, 0.385), (0.62, 0.50), (0.50, 0.72), (0.18, 0.86), (-0.20, 0.86), (-0.50, 0.72)], 10, closed=True)
    b.polygon(body, fill=tint("muted", 0.72), color="ink", width=0.9)
    for x in np.linspace(-0.40, 0.40, 14):
        b.path([(x, 0.345 + 0.22 * x * x), (x * 0.98, 0.42 + 0.2 * x * x)], color="ink", width=0.45)
    for x, y in ((-0.30, 0.60), (-0.12, 0.71), (0.05, 0.56), (0.20, 0.70), (0.36, 0.58)):
        b.polygon(oval(x, y, 0.065, 0.055, 24), fill=GREY, color=None)
    say(b, 0.0, 1.08, "osteoclast")
    lead(b, (0.0, 0.99), (0.0, 0.84))
    b.caption = "dig: about a month"

    bone(d)
    d.polygon(np.vstack([PIT, [(0.80, T + 0.02), (-0.80, T + 0.02)]]), fill="white", color=None)
    level = sh.spline([(-0.72, 0.53), (-0.45, 0.49), (0.0, 0.47), (0.45, 0.49), (0.72, 0.53)], 8)
    low = PIT[(PIT[:, 1] <= 0.53)]
    d.polygon(np.vstack([low, level[::-1]]), fill=SHADE, color=None)
    d.path(PIT, color="ink", width=0.8)
    osteocyte(d, -0.1, 0.38, 0.05, 0.0)
    for k in range(8):
        x = -0.595 + 0.17 * k
        y = 0.475 + 0.09 * x * x + 0.012
        d.rounded_rect(x - 0.078, y, x + 0.078, y + 0.17, 0.03, fill="white", color="ink", width=0.8)
        d.circle((x, y + 0.095), 0.032, fill=GREY, color=None)
    cover(d, -1.25, -0.80, 2)
    cover(d, 0.80, 1.25, 2)
    say(d, 0.0, 1.08, "osteoblasts")
    lead(d, (0.0, 0.99), (-0.08, 0.66))
    d.caption = "fill: about three months"

    bone(e)
    e.polygon(np.vstack([PIT, [(0.80, T), (-0.80, T)]]), fill=SHADE, color=None)
    e.path(PIT, color="ink", width=1.2)
    e.segment((-1.25, T), (1.25, T), width=0.7)
    for x, y, q in FILL:
        osteocyte(e, x, y, 0.055, q)
    cover(e, -1.25, 1.25, 8)
    say(e, 0.0, 1.08, "new bone")
    lead(e, (0.0, 0.99), (0.0, 0.56))
    e.caption = "rest again"
