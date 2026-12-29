"""Helpers of the figures of M2, Chapter 1, "The map of metabolism". One unit of a drawing is one inch on the page.

The map and the shapes of the carriers come from `_m2_map.py`. A carbon atom is a disc with its number in glucose."""

import math

import numpy as np
from _m2_map import inch  # noqa: F401
from bhb.figlib import BACK, tint

GREY, PALE, LINE = "#B3B9C2", "#F4F5F7", 1.0
CRUST, CRUMB = "#C58B4E", "#F6E9D6"


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the first|the second". The key in the Vietnamese map has two
    backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def carbon(c, p, n="", hot=False, r=0.095):
    """A carbon atom with its number; the one that the eye follows is full."""
    c.circle(p, r, n=32, fill="accent" if hot else "white", color="accent" if hot else "ink", width=0.9, layer=5)
    if n:
        c.label(p, f"{n}", pos="center", color="white" if hot else "ink")


def carbons(c, x, y, row, hot=(3,), step=0.24, r=0.095):
    """Carbon atoms in a row, joined by bonds. Gives back their places."""
    at = {n: (x + k * step, y) for k, n in enumerate(row)}
    c.segment((x, y), (x + (len(row) - 1) * step, y), width=1.1, layer=2)
    for n, p in at.items():
        carbon(c, p, n, n in hot, r)
    return at


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, arrow="->", **kw)


def bread(c, x, y, s=1.0):
    """A slice of bread, about 0.6 wide."""
    half = [(0.0, -0.27), (0.24, -0.27), (0.25, 0.0), (0.24, 0.05), (0.31, 0.12), (0.28, 0.24), (0.14, 0.29), (0.0, 0.3)]
    pts = np.array(half + [(-a, b) for a, b in half[::-1][1:-1]])
    c.spline(np.array([x, y]) + s * pts, closed=True, fill=CRUMB, color=CRUST, width=2.0)
    rs = np.random.RandomState(4)
    for _ in range(9):
        a, b = rs.uniform(-0.17, 0.17), rs.uniform(-0.18, 0.2)
        c.circle((x + s * a, y + s * b), 0.014 * s, n=12, fill="#E3C79E", color="#E3C79E", width=0.2)


def hexagon(c, p, r=0.12, fill="white", color="ink", width=1.0):
    x, y = p
    pts = [(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)]
    c.path(pts, closed=True, fill=fill, color=color, width=width)


def pool(c, x, y, wide=0.9, high=0.55, level=0.62, fill=None):
    """A basin with its middle at x and its bottom at y. Gives back the height of the water."""
    a, top = wide / 2, y + level * high
    c.polygon([(x - a, y), (x + a, y), (x + a, top), (x - a, top)], fill=fill or tint("water", 0.75), color=None)
    c.segment((x - a, top), (x + a, top), color="water", width=1.0)
    c.path([(x - a, y + high), (x - a, y), (x + a, y), (x + a, y + high)], color="ink", width=1.4)
    return top


def turn(c, x, y, r, a0, a1, **kw):
    """An arrow round (x, y) from the angle a0 to a1 in degrees; a1 below a0 is clockwise."""
    t = np.radians(np.linspace(a0, a1, 30))
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), arrow="->", **kw)
