"""Helpers shared by the figures of F12, Chapter 2, "The brown apple". One unit of a drawing is one inch on the page.

Each thing is drawn from points in its own box, about one unit long, and `put` moves, turns and scales it. The accent, a rust
red, stands for brown: the more of it, the browner the thing.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "F12"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
SOFT = tint("ink", 0.80)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.92)
FLESH = tint("accent", 0.96)
BROWN = tint("accent", 0.35)
RIPE = tint("accent", 0.70)
GREEN = tint("ink", 0.72)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def box(x, y, a, b, power=4.0, n=64):
    """A box with round corners and the half sides a and b."""
    return sh.blob(a, b, rough=0, n=n, power=power) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def mirror(half, n=8):
    """A closed outline from its right half, given from the top to the bottom, both on the line x = 0."""
    p = sh.spline(half, n)
    return np.vstack([p, (p * [-1, 1])[::-1][1:-1]])


def curve(pts, n=80):
    """A smooth line through the points with n equal steps."""
    p = sh.spline(list(pts), 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


# ------------------------------------------------------------------------------------------------ fruit
APPLE = mirror([(0, 0.32), (0.05, 0.37), (0.16, 0.425), (0.32, 0.40), (0.45, 0.25), (0.485, 0.04), (0.43, -0.20), (0.31, -0.39), (0.17, -0.455), (0.06, -0.435), (0, -0.40)])
CORE = mirror([(0, 0.17), (0.07, 0.10), (0.115, 0.0), (0.105, -0.12), (0.05, -0.21), (0, -0.25)])


def apple_half(c, q, face=FLESH, k=1.0):
    """The cut side of half an apple, about 1 wide. face is the colour of the flesh."""
    line(c, *q([(0, 0.24), (0.015, 0.40), (0.07, 0.54)]), width=2.2 * k)
    c.polygon(q(APPLE), fill=MID, color="ink", width=1.0 * k)
    c.polygon(q(APPLE * 0.925 + [0, -0.004]), fill=face, color=None)
    c.polygon(q(CORE), color=GREY, width=0.7 * k)
    line(c, *q([(0, 0.17), (0, 0.33)]), color=GREY, width=0.7 * k)
    for m in (1, -1):
        c.polygon(q(closed((0.045 * m, 0.045), (0.075 * m, -0.03), (0.055 * m, -0.10), (0.025 * m, -0.05), n=5)), fill=DARK, color="ink", width=0.5 * k)


def apple_whole(c, q, k=1.0):
    c.polygon(q(APPLE), fill=PALE, color="ink", width=1.0 * k)
    line(c, *q([(0, 0.30), (0.015, 0.42), (0.07, 0.56)]), width=2.2 * k)
    line(c, *q([(-0.12, 0.33), (0.0, 0.29), (0.13, 0.33)]), width=0.8 * k)


def wedge(c, q, face=FLESH, k=1.0):
    """A wedge of apple from the side: the skin below as a bow, the cut face above."""
    c.polygon(q(closed((-0.50, 0.16), (-0.30, -0.10), (0.0, -0.20), (0.30, -0.10), (0.50, 0.16), (0.25, 0.06), (0.0, 0.02), (-0.25, 0.06))), fill=MID, color="ink", width=1.0 * k)
    c.polygon(q(closed((-0.49, 0.17), (-0.26, -0.03), (0.0, -0.10), (0.26, -0.03), (0.49, 0.17), (0.22, 0.17), (0.0, 0.12), (-0.22, 0.17))), fill=face, color="ink", width=0.7 * k)


def lemon_half(c, q, k=1.0):
    """The cut side of half a lemon, 1 wide."""
    c.polygon(q(oval(0, 0, 0.5, 0.46)), fill=PALE, color="ink", width=1.0 * k)
    c.polygon(q(oval(0, 0, 0.43, 0.39)), fill="white", color=None)
    for i in range(8):
        a = np.linspace(i * 45 + 5, i * 45 + 40, 9) * np.pi / 180
        p = [(0.05 * np.cos(a[4]), 0.05 * np.sin(a[4]))] + [(0.39 * np.cos(x), 0.355 * np.sin(x)) for x in a]
        c.polygon(q(p), fill=tint("muted", 0.86), color=GREY, width=0.5 * k)


BANANA = curve([(-0.52, 0.22), (-0.36, 0.0), (-0.08, -0.13), (0.22, -0.08), (0.45, 0.14)], 60)
BANANA_WIDE = np.interp(np.linspace(0, 1, 60), [0, 0.07, 0.12, 0.30, 0.60, 0.85, 0.96, 1], [0.055, 0.05, 0.09, 0.19, 0.215, 0.14, 0.06, 0.05])


def banana(c, q, fill=RIPE, k=1.0, spots=()):
    """A banana, about 1 long, with its stalk at the left. spots are pairs (share of the length, place across)."""
    c.polygon(q(sh.tube(BANANA, BANANA_WIDE)), fill=fill, color="ink", width=1.0 * k)
    e = BANANA[7:-4] + np.stack([0.0 * BANANA[7:-4, 0], 0.028 * np.sin(np.linspace(0, np.pi, len(BANANA[7:-4])))], axis=1)
    line(c, *q(e[::7]), color="ink", width=0.6 * k)
    c.polygon(q(sh.tube(BANANA[:4], 0.06)), fill=DARK, color=None)
    c.polygon(q(sh.tube(BANANA[-2:], 0.05)), fill=DARK, color=None)
    for t, d in spots:
        i = int(t * 59)
        c.polygon(q(oval(BANANA[i, 0], BANANA[i, 1] + d, 0.026, 0.020, 16)), fill=BROWN, color=None)


# ------------------------------------------------------------------------------------------------ things of the kitchen
def knife(c, q, k=1.0):
    """A knife, 1 long, with its point at the left and the edge below."""
    c.polygon(q([(-0.50, 0.04)] + list(sh.spline([(-0.50, 0.04), (-0.44, -0.03), (-0.30, -0.065), (0.12, -0.065)], 8)) + [(0.12, 0.045)]), fill=FAINT, color="ink", width=0.9 * k)
    c.polygon(q(box(0.31, -0.005, 0.20, 0.055, 5)), fill=DARK, color="ink", width=0.8 * k)
    for x in (0.23, 0.38):
        c.circle(q([(x, -0.005)])[0], 0.012, fill="white", color=None)


def bottle(c, q, k=1.0, level=0.30):
    """A bottle of oil, 1 high, with its foot at y = 0. level is the height of the oil."""
    half = [(0, 1.0), (0.055, 1.0), (0.06, 0.80), (0.075, 0.72), (0.15, 0.62), (0.165, 0.52), (0.165, 0.04), (0.14, 0.0), (0, 0.0)]
    out = np.array(half + [(-x, y) for x, y in half[::-1]][1:-1])
    c.polygon(q(out), fill="white", color=None)
    c.polygon(q([(0.155, level), (0.155, 0.04), (0.13, 0.012), (-0.13, 0.012), (-0.155, 0.04), (-0.155, level)]), fill=RIPE, color=None)
    c.path(q([(-0.155, level), (0.155, level)]), color="ink", width=0.7 * k)
    c.polygon(q(out), color="ink", width=1.1 * k)
    c.polygon(q([(-0.065, 0.93), (0.065, 0.93), (0.065, 1.03), (-0.065, 1.03)]), fill=DARK, color="ink", width=0.6 * k)


def clock(c, x, y, r, k=1.0):
    c.circle((x, y), r, fill="white", color="ink", width=1.6 * k)
    for i in range(12):
        a = i * np.pi / 6
        c.path([(x + 0.80 * r * np.sin(a), y + 0.80 * r * np.cos(a)), (x + 0.92 * r * np.sin(a), y + 0.92 * r * np.cos(a))], color="ink", width=0.8 * k)
    line(c, (x, y), (x, y + 0.68 * r), width=1.4 * k)
    line(c, (x, y), (x + 0.40 * r, y + 0.23 * r), width=1.9 * k)


def sun(c, x, y, r):
    c.circle((x, y), r, fill=PALE, color="ink", width=0.9)
    for i in range(12):
        a = i * np.pi / 6
        c.path([(x + 1.28 * r * np.cos(a), y + 1.28 * r * np.sin(a)), (x + 1.62 * r * np.cos(a), y + 1.62 * r * np.sin(a))], color="ink", width=0.9)


# ------------------------------------------------------------------------------------------------ helpers and what they work on
def enzyme(c, q, k=1.0, fill=GREY, gape=1.0):
    """A helper with a hollow at its top, 2 wide. gape scales the hollow."""
    a = np.radians(np.linspace(90 + 38 * gape, 450 - 38 * gape, 44))
    p = np.stack([1.0 * np.cos(a), 0.92 * np.sin(a)], axis=1)
    g = np.array([(0.42 * gape, 0.42), (0.20 * gape, 0.10), (0, 0.0), (-0.20 * gape, 0.10), (-0.42 * gape, 0.42)])
    c.polygon(q(np.vstack([p, g])), fill=fill, color="ink", width=1.0 * k)


def beads(c, pts, r, fill="white", k=1.0):
    c.path(list(pts), color="ink", width=1.2 * k)
    for x in pts:
        c.circle(x, r, fill=fill, color="ink", width=0.9 * k)
