"""E1, Chapter 16, fig:e1-16-summary (summary.md). Three ways in which people change populations. The dots are made up."""

import numpy as np

from _e1_16 import CODE, cross, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
GREY = tint("ink", 0.62)


def ring_of(c, x, y, r=0.46):
    c.circle((x, y), r, fill=tint("ink", 0.95), color="ink", width=0.8)


def grid(n, step):
    """n places near the middle, in rows that are shifted."""
    out = []
    for j in range(-4, 5):
        for i in range(-4, 5):
            out.append(((i + 0.5 * (j % 2)) * step, j * 0.87 * step))
    return sorted(out, key=lambda p: (round(np.hypot(*p), 4), p))[:n]


def dots(c, x, y, kinds, r=0.055, step=0.15):
    """A population: kinds is a list of (radius factor, fill) for the places from the middle outwards."""
    ring_of(c, x, y)
    for (dx, dy), (k, fill) in zip(grid(len(kinds), step), kinds, strict=True):
        c.circle((x + dx, y + dy), r * k, fill=fill, color="ink", width=0.6, n=20)


def arrow(c, y0, x0, x1, y1=None):
    c.path([(x0, y0), (x1, y0 if y1 is None else y1)], color="ink", width=1.1, arrow="->")


@figure("e1-16-summary", size=(W, H), aspect="equal",
        alt="Three rows. People kill: a population of open dots with one filled dot becomes filled after a drug, a spray or"
            " a toxin; the answer is several drugs at once or a refuge. People choose: dots of three sizes become large"
            " when the largest are kept and small when the largest are taken. People divide: a small group of one kind"
            " gets new members and then holds several kinds.")
def summary(c):
    c.view(0, W, 0, H)
    left, right = 1.5, 3.62
    # people kill
    y = 2.98
    c.text((0.05, y), "\\strut people kill", pos="right")
    dots(c, left, y, [(1, "white")] * 5 + [(1, "accent")] + [(1, "white")] * 13)
    arrow(c, y, 2.06, 3.06)
    c.text((2.54, y + 0.14), "\\strut drug, spray")
    dots(c, right, y, [(1, "accent")] * 19)
    c.text((4.18, y + 0.17), "\\strut the answer:", pos="right", color="mutedtext")
    c.text((4.18, y), "\\strut several drugs", pos="right")
    c.text((4.18, y - 0.17), "\\strut or a refuge", pos="right")
    # people choose
    y = 1.78
    size = [0.55, 1.35, 0.95, 0.55, 1.35, 0.95, 0.55, 0.95, 1.35, 0.55, 0.95, 1.35, 0.55, 0.95, 1.35, 0.95, 0.55, 1.35, 0.95]
    c.text((0.05, y), "\\strut people choose", pos="right")
    dots(c, left, y, [(k, GREY) for k in size], step=0.155)
    arrow(c, y + 0.06, 2.06, 3.06, y + 0.2)
    arrow(c, y - 0.06, 2.06, 3.06, y - 0.2)
    c.text((2.52, y + 0.32), "\\strut keep the largest")
    c.text((2.52, y - 0.32), "\\strut take the largest")
    for yy, k, n, name in ((y + 0.29, 1.35, 7, "maize"), (y - 0.29, 0.6, 7, "fish")):
        c.circle((right, yy), 0.26, fill=tint("ink", 0.95), color="ink", width=0.8)
        for dx, dy in grid(n, 0.165 if k > 1 else 0.13):
            c.circle((right + dx, yy + dy), 0.055 * k, fill=GREY, color="ink", width=0.6, n=20)
        c.text((4.18, yy), "\\strut " + name, pos="right")
    # people divide
    y = 0.58
    c.text((0.05, y), "\\strut people divide", pos="right")
    c.circle((left, y), 0.24, fill=tint("ink", 0.95), color="ink", width=0.8)
    for dx, dy in grid(7, 0.15):
        c.circle((left + dx, y + dy), 0.055, fill=GREY, color="ink", width=0.6, n=20)
    arrow(c, y, 2.06, 3.06)
    for k, f in enumerate(("accent", "white", "ink")):
        c.circle((2.39 + 0.15 * k, y + 0.13), 0.055, fill=f, color="ink", width=0.6, n=20)
    c.text((2.54, y - 0.15), "\\strut new members")
    pool = [GREY, "accent", GREY, "white", "ink"]
    dots(c, right, y, [(1, pool[k % 5]) for k in range(19)])
    c.text((4.18, y), "\\strut panthers", pos="right")
