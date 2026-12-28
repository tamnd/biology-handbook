"""A1, Chapter 15, fig:a1-15-colony (section 4). Members with different work in a bryozoan, and two star sea squirts that join or reject."""

import numpy as np

from _a1_15 import CODE, GUEST, SKIN, boxes, flower, lead, lines, oval, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5


def beak(c, x, y, m):
    """A beak on a short neck beside a box; m = 1 looks to the right."""
    c.path([(x, y), (x + 0.07 * m, y + 0.03)], color="ink", width=1.6)
    c.spline([(x + 0.05 * m, y + 0.0), (x + 0.10 * m, y + 0.12), (x + 0.22 * m, y + 0.13), (x + 0.32 * m, y + 0.02), (x + 0.21 * m, y + 0.05), (x + 0.14 * m, y - 0.01)], closed=True, fill="white", color="ink", width=0.8)
    c.path([(x + 0.14 * m, y - 0.01), (x + 0.21 * m, y - 0.05), (x + 0.28 * m, y - 0.03)], color="ink", width=1.4)


def jelly(c, x, y, r):
    c.spline([(x + a * r, y + b * r) for a, b in ((-1.0, 0.1), (-0.7, 0.78), (0.1, 0.95), (0.8, 0.72), (1.0, 0.0), (0.8, -0.72), (0.0, -0.95), (-0.75, -0.75))], closed=True, fill=tint("water", 0.80), color="muted", width=0.8)


def vessel(c, *pts):
    c.spline(list(pts), color=GUEST, width=1.6, cap="round")


@figure("a1-15-colony", size=(W, H), aspect="equal",
        alt="Left: a twig of two rows of boxes with three rings of tentacles, two small beaks on short necks, threads at the foot and a cord through all boxes. Right, above: two colonies of"
            " stars in jelly whose blood vessels have grown together. Right, below: two colonies whose vessels end at a dark line.")
def colony(c):
    c.view(0, W, 0, H)
    x, y = 0.86, 0.68
    rect(c, 0.12, 0.16, 1.60, 0.26, fill=tint("muted", 0.6), color=None)
    for a in ((-0.26, 0.27), (-0.12, 0.26), (0.02, 0.26), (0.16, 0.27), (0.30, 0.27)):
        c.spline([(x, y + 0.02), (x + a[0] * 0.5, 0.48), (x + a[0], a[1])], color="ink", width=1.1)
    up = {(-1, 1), (1, 2), (-1, 3)}
    boxes(c, x, y, 4, 0.30, 0.52, up=up, reach=0.32)
    c.spline([(x + 0.09 * (-1) ** k, y + 0.08 + 0.26 * k) for k in range(9)], color=GUEST, width=1.8)
    beak(c, x + 0.29, y + 0.62, 1)
    beak(c, x - 0.29, y + 1.34, -1)
    lines(c, 1.82, 2.74, ["feeds"], pos="right")
    lead(c, (1.80, 2.72), (1.40, 2.38))
    lines(c, 1.82, 1.52, ["snaps"], pos="right")
    lead(c, (1.80, 1.50), (1.49, 1.36))
    lines(c, 1.82, 1.00, ["a cord", "shares food"], pos="right")
    lead(c, (1.80, 0.99), (0.80, 1.00))
    lines(c, 1.82, 0.42, ["holds"], pos="right")
    lead(c, (1.80, 0.42), (1.17, 0.36))
    say(c, x, 3.38, "\\textbf{one colony}")
    c.segment((2.66, 0.12), (2.66, H - 0.08), color="muted", width=0.8)
    # two colonies
    say(c, 4.0, 3.38, "\\textbf{two colonies meet}")
    for yy, joined in ((2.62, True), (1.02, False)):
        for m in (-1, 1):
            jelly(c, 4.0 + 0.56 * m, yy, 0.53)
            flower(c, 4.0 + 0.62 * m, yy + 0.18, 0.21, n=7, turn=20 * m)
            flower(c, 4.0 + 0.66 * m, yy - 0.24, 0.19, n=6, turn=10)
        if joined:
            for v in (0.22, 0.0, -0.22):
                vessel(c, (3.70, yy + v), (3.9, yy + v + 0.03), (4.1, yy + v - 0.03), (4.30, yy + v))
        else:
            c.spline([(4.0, yy + 0.42), (4.02, yy + 0.2), (3.98, yy - 0.05), (4.01, yy - 0.25), (4.0, yy - 0.42)], color="ink", width=3.2)
            for v in (0.22, 0.0, -0.22):
                for m in (-1, 1):
                    vessel(c, (4.0 + 0.30 * m, yy + v), (4.0 + 0.11 * m, yy + v))
                    c.circle((4.0 + 0.10 * m, yy + v), 0.03, fill="ink", color=None, n=14)
    lines(c, 4.0, 1.94, ["one allele in common:", "they join"])
    lines(c, 4.0, 0.33, ["none in common:", "they reject each other"])
