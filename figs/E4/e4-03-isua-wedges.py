"""E4, Chapter 3, fig:e4-03-isua-wedges (06-the-wedges-of-isua.md). The same cut face and two blocks: free cones, and ridges as Allwood
and co-workers (2018) and Zawaski and co-workers (2020) describe them. Our own drawing."""

import numpy as np

from _e4_03 import CODE, SAND, SAND_PALE, STONE, STONE_PALE, lead, pale, say, triangle, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = 2.56, 1.75
BACK = np.array([0.36, 0.62])       # one unit of depth on the page
X0, X1, LEVEL = 0.1, 2.12, 0.55
TOPS = (0.46, 1.11, 1.76)
HALF, HIGH = 0.25, 0.46
SIDE, LIT = pale(0.35, "#A97B3C"), pale(0.68, "#A97B3C")


def P(x, y, z):
    """A point x to the right, y back into the block (0 to 1) and z up."""
    return np.array([x, z]) + BACK * y


def block(c):
    c.polygon([P(X0, 0, LEVEL), P(X1, 0, LEVEL), P(X1, 1, LEVEL), P(X0, 1, LEVEL)], fill=SAND_PALE, color="ink", width=0.8)
    c.polygon([P(X1, 0, 0.12), P(X1, 1, 0.12), P(X1, 1, LEVEL), P(X1, 0, LEVEL)], fill=STONE, color="ink", width=0.8)


def front(c):
    c.polygon([(X0, 0.12), (X1, 0.12), (X1, LEVEL), (X0, LEVEL)], fill=STONE_PALE, color="ink", width=0.8)
    for y in np.linspace(0.12, LEVEL, 6)[1:-1]:
        c.segment((X0, y), (X1, y), color="ink", width=0.5)
    for x in TOPS:
        triangle(c, x, LEVEL, HALF, HIGH, width=1.4)


def cone(c, x, y, a=HALF, h=HIGH, half=False):
    """A cone on the block; half = only the part behind the cut face."""
    t = np.linspace(0, np.pi if half else 2 * np.pi, 48)
    deep = a / 1.25                                     # the depth that looks as long as a
    base = np.array([P(x + a * np.cos(q), y + deep * np.sin(q), LEVEL) for q in t])
    tip = P(x, y, LEVEL + h)
    c.polygon(sh.hull(np.vstack([base, tip])), fill=LIT, color="ink", width=0.9)
    if not half:
        right = np.array([P(x + a * np.cos(q), y + deep * np.sin(q), LEVEL) for q in np.linspace(-1.0, 0.75, 14)])
        c.polygon(np.vstack([right, tip]), fill=SIDE, color=None)
        for k in (0.35, 0.68):
            ring = np.array([P(x + a * (1 - k) * np.cos(q), y + deep * (1 - k) * np.sin(q), LEVEL + h * k) for q in np.linspace(-np.pi * 0.95, -0.05, 20)])
            c.path(ring, color="ink", width=0.5)


@figure("e4-03-isua-wedges", size=(w(1), 2.15), panels=2,
        alt="Two blocks with the same front face, three layered triangles. On the first block rounded cones stand free behind the face. On the second, three ridges run straight back.")
def wedges(a, b):
    for c in (a, b):
        c.view(0, W, 0, H)
        block(c)
    for x in (0.52, 1.2, 1.84):
        cone(a, x - 0.02, 0.74, a=0.21, h=0.38)
    for x in TOPS:
        cone(a, x, 0.0, half=True)
    front(a)
    a.caption = "cones"
    for x in TOPS:
        b.polygon([P(x - HALF, 0, LEVEL), P(x, 0, LEVEL + HIGH), P(x, 1, LEVEL + HIGH), P(x - HALF, 1, LEVEL)], fill=LIT, color="ink", width=0.8)
        b.polygon([P(x + HALF, 0, LEVEL), P(x, 0, LEVEL + HIGH), P(x, 1, LEVEL + HIGH), P(x + HALF, 1, LEVEL)], fill=SIDE, color="ink", width=0.8)
        for k in (0.33, 0.67):
            b.segment(P(x + HALF * k, 0, LEVEL + HIGH * (1 - k)), P(x + HALF * k, 1, LEVEL + HIGH * (1 - k)), color="ink", width=0.5)
    front(b)
    b.caption = "ridges"
