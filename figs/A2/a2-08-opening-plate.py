"""A2, Chapter 8, fig:a2-08-opening-plate (index.md). A ward in winter with a bottle of extract, a second small bottle and a bed. No picture was used."""

import numpy as np

from _a2_08 import GREY, PALE, line, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
WALL = tint("muted", 0.86)
FLOOR = tint("ink", 0.62)
WOOD = tint("ink", 0.50)
SKY = tint("ink", 0.80)
MUCK = tint("accent", 0.25)
FOOT = 0.42


def bottle(c, x, y, wide, tall, part, fluid):
    """A glass bottle that stands at (x, y), full to the given part of its body."""
    r, n, body = wide / 2, wide * 0.19, tall * 0.70
    c.polygon([(x - r + 0.02, y + 0.02), (x + r - 0.02, y + 0.02), (x + r - 0.02, y + body * part), (x - r + 0.02, y + body * part)], fill=fluid, color=None)
    out = [(x - r, y), (x + r, y), (x + r, y + body * 0.90), (x + n, y + body + 0.07), (x + n, y + tall - 0.07), (x - n, y + tall - 0.07), (x - n, y + body + 0.07), (x - r, y + body * 0.90)]
    c.path(out, color="ink", width=1.3, closed=True)
    c.polygon([(x - n * 0.95, y + tall - 0.10), (x + n * 0.95, y + tall - 0.10), (x + n * 1.2, y + tall + 0.03), (x - n * 1.2, y + tall + 0.03)], fill=WOOD, color="ink", width=0.8)
    c.path([(x - r + 0.05, y + body * 0.30), (x - r + 0.05, y + body * 0.78)], color="white", width=1.6)
    c.path([(x - r, y + body * part), (x + r, y + body * part)], color="ink", width=0.7)


def branch(c, x, y, angle, long, rs, deep=0):
    a = np.radians(angle)
    q = (x + long * np.cos(a), y + long * np.sin(a))
    c.path([(x, y), q], color=tint("ink", 0.25), width=max(0.6, 2.2 - 0.6 * deep))
    if deep < 3:
        for d in (-1, 1):
            branch(c, q[0], q[1], angle + d * rs.uniform(16, 34), long * rs.uniform(0.62, 0.78), rs, deep + 1)


@figure("a2-08-opening-plate", size=(W, H), aspect="equal",
        alt="A hospital room in winter. On the left a small table with a glass bottle that is a quarter full of a brown fluid, a second small bottle and a lamp. "
            "On the right a bed with high rails and a person under a blanket, with the head on a pillow. Between them a window with snow on the sill and bare "
            "branches outside.")
def plate(c):
    c.view(0, W, 0, H)
    rs = sh.rng("a2-08", "tree", 4)
    c.polygon([(0.02, FOOT), (W - 0.02, FOOT), (W - 0.02, H - 0.02), (0.02, H - 0.02)], fill=WALL, color=None)
    c.polygon([(0.02, 0.02), (W - 0.02, 0.02), (W - 0.02, FOOT), (0.02, FOOT)], fill=FLOOR, color=None)
    c.segment((0.02, FOOT), (W - 0.02, FOOT), color="ink", width=1.0)
    # the window
    x0, x1, y0, y1 = 1.98, 3.12, 1.55, 3.05
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=SKY, color=None)
    c.polygon(np.vstack([[(x0, y0)], sh.spline([(x0, y0 + 0.28), (x0 + 0.35, y0 + 0.34), (x0 + 0.75, y0 + 0.24), (x1, y0 + 0.30)], 8), [(x1, y0)]]), fill="white", color=None)
    branch(c, 2.72, y0 + 0.26, 96, 0.42, rs)
    for _ in range(26):
        c.circle((rs.uniform(x0 + 0.05, x1 - 0.05), rs.uniform(y0 + 0.4, y1 - 0.05)), 0.014, fill="white", color=None, n=10)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=2.6, closed=True)
    c.segment(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), color="ink", width=1.6)
    c.segment((x0, 2.36), (x1, 2.36), color="ink", width=1.6)
    c.polygon([(x0 - 0.10, y0 - 0.09), (x1 + 0.10, y0 - 0.09), (x1 + 0.10, y0), (x0 - 0.10, y0)], fill="white", color="ink", width=0.9)
    # the table
    c.polygon([(0.20, 1.20), (1.66, 1.20), (1.66, 1.29), (0.20, 1.29)], fill=WOOD, color="ink", width=0.9)
    for x in (0.30, 1.50):
        c.polygon([(x, 0.24), (x + 0.07, 0.24), (x + 0.07, 1.20), (x, 1.20)], fill=WOOD, color="ink", width=0.9)
    c.segment((0.37, 0.55), (1.50, 0.55), color="ink", width=1.6)
    bottle(c, 0.98, 1.29, 0.44, 0.98, 0.25, MUCK)
    bottle(c, 1.44, 1.29, 0.22, 0.46, 0.62, tint("accent", 0.86))
    # the lamp
    c.polygon([(0.30, 1.29), (0.62, 1.29), (0.56, 1.35), (0.36, 1.35)], fill=GREY, color="ink", width=0.8)
    c.segment((0.46, 1.35), (0.46, 1.95), color="ink", width=1.8)
    c.polygon([(0.24, 1.93), (0.68, 1.93), (0.56, 2.24), (0.36, 2.24)], fill="white", color="ink", width=1.0)
    # the bed
    for x, tall in ((3.36, 1.62), (5.12, 1.26)):
        c.rounded_rect(x - 0.03, 0.24, x + 0.03, tall, 0.025, fill="white", color="ink", width=0.9)
    a, b = 3.36, 5.12
    c.polygon([(a, 0.66), (b, 0.66), (b, 0.90), (a, 0.90)], fill="white", color="ink", width=0.9)
    c.polygon(sh.spline([(3.43, 0.90), (3.42, 1.08), (3.62, 1.16), (3.96, 1.07), (4.00, 0.90)], 8), fill="white", color="ink", width=0.9)
    c.polygon(oval(3.76, 1.19, 0.155, 0.14), fill=tint("accent", 0.80), color="ink", width=1.0)
    c.polygon(sh.spline([(3.61, 1.21), (3.60, 1.31), (3.72, 1.37), (3.86, 1.33), (3.80, 1.27), (3.68, 1.27)], 8, closed=True), fill="ink", color=None)
    c.polygon(sh.spline([(3.92, 0.90), (3.94, 1.08), (4.12, 1.20), (4.45, 1.17), (4.72, 1.10), (4.92, 1.20), (5.03, 1.04), (5.05, 0.90)], 8), fill=PALE, color="ink", width=1.0)
    c.path([(5.05, 0.90), (3.92, 0.90)], color="ink", width=1.0)
    line(c, (4.20, 1.17), (4.24, 1.04), (4.22, 0.94), width=0.6)
    line(c, (4.62, 1.10), (4.66, 1.02), (4.64, 0.94), width=0.6)
    c.segment((a, 0.60), (b, 0.60), color="ink", width=1.8)
    say(c, 0.98, 2.50, "extract of the pancreas")
    c.path([(0.98, 2.42), (0.98, 2.34)], color="ink", width=0.6)
