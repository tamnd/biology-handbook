"""M2, Chapter 1, fig:m2-01-opening-plate. One poster, seen twice."""

import numpy as np
from _m2_01 import GREY, inch, turn
from bhb.figlib import figure

W, H = 2.45, 1.9
SPINE = [(0.0, 0.78), (0.0, 0.52), (0.0, 0.26), (0.0, 0.0), (0.0, -0.2)]
HUBS = [(0.0, 0.26), (0.0, 0.0), (-0.42, -0.12), (0.24, -0.44)]


def web():
    """Points on a loose grid, and lines between neighbours: a poster of paths that nobody can read."""
    rs = np.random.RandomState(11)
    pts = [(x + rs.uniform(-0.05, 0.05), y + rs.uniform(-0.04, 0.04)) for x in np.arange(-1.1, 1.11, 0.157) for y in np.arange(-0.83, 0.84, 0.138)]
    pts = np.array([p for p in pts if abs(p[0]) > 0.1 or p[1] < -0.75])
    pts = np.array([p for p in pts if np.hypot(p[0], p[1] + 0.44) > 0.34])
    ways = set()
    for i, p in enumerate(pts):
        d = np.hypot(*(pts - p).T)
        for j in np.argsort(d)[1:4]:
            if rs.rand() < 0.72:
                ways.add((min(i, int(j)), max(i, int(j))))
    return pts, sorted(ways), rs


def poster(c, x, y, spine):
    c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.02, fill="white", color="ink", width=1.4)
    pts, ways, rs = web()
    at = np.array([x, y])
    grey = GREY if spine else "ink"
    wide = 0.5 if spine else 0.7
    for i, j in ways:
        p, q = pts[i], pts[j]
        u = (q - p) * 0.12
        c.path([at + p + u, at + q - u], color=grey, width=wide, arrow="->" if rs.rand() < 0.5 else "")
    c.stipple(at + pts, 0.03, color=grey)
    col, thick = ("accent", 2.0) if spine else ("ink", 0.8)
    for p, q in zip(SPINE, SPINE[1:], strict=False):
        c.path([at + p + (0, -0.05), at + q + (0, 0.05)], color=col, width=thick, arrow="->")
    for a in (80, 200, 320):
        turn(c, x, y - 0.44, 0.24, a, a - 100, color=col, width=thick)
    for p in HUBS[2:3]:
        c.path([at + p, at + (-0.2, -0.36)], color=col, width=thick)
        c.path([at + p, at + (-0.05, 0.0)], color=col, width=thick)
    if spine:
        for p in HUBS:
            c.circle(at + p, 0.065, n=32, fill="accent", color="white", width=0.8, layer=6)


def reader(c, x, y):
    """A person seen from behind."""
    c.spline([(x - 0.42, y - 0.42), (x - 0.4, y - 0.12), (x - 0.2, y + 0.03), (x, y + 0.06), (x + 0.2, y + 0.03), (x + 0.4, y - 0.12), (x + 0.42, y - 0.42)], color="ink", fill="#59616D", width=0.8, layer=6)
    c.spline([(x - 0.09, y - 0.02), (x - 0.17, y + 0.22), (x - 0.12, y + 0.4), (x, y + 0.45), (x + 0.12, y + 0.4), (x + 0.17, y + 0.22), (x + 0.09, y - 0.02)], closed=True, color="ink", fill="#2F353D", width=0.8, layer=7)


@figure(
    "m2-01-opening-plate",
    size=(5.25, 2.95),
    alt=(
        "The same wall poster, drawn twice. Left: a sheet full of dots and small arrows in one colour, with a person seen from"
        " behind who stands before it. Right: the same sheet with the small arrows in grey, and in colour one line down the"
        " middle, a ring at its foot, and four large dots where many ways meet."
    ))
def plate(c):
    inch(c)
    poster(c, 0, 0, False)
    poster(c, 2.75, 0, True)
    reader(c, -0.55, -1.12)
    c.text((0.35, -1.2), "at first sight")
    c.text((2.75, -1.2), "after this chapter")
