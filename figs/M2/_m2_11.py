"""Helpers of the figures of M2, Chapter 11, "Burning fat". One unit of a drawing is one inch on the page.

The map and the shapes of the carriers come from `_m2_map.py`. A carbon atom is a disc, with its number in the chain where
the text needs it. The accent marks the atoms or the thing that the eye follows; all else is ink and grey."""

import math

import numpy as np
from _m2_map import FRONT, coin, diamond, hexa, inch, metabolic_map, square  # noqa: F401
from bhb.figlib import BACK, tint

GREY, PALE = "#B3B9C2", "#F4F5F7"


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the first|the second". The key in the Vietnamese map has two
    backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06, **kw):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=kw.pop("layer", BACK), **kw)


def carbon(c, p, n="", hot=False, r=0.095, layer=5):
    """A carbon atom with its number; the one that the eye follows is full."""
    c.circle(p, r, n=32, fill="accent" if hot else "white", color="accent" if hot else "ink", width=0.9, layer=layer)
    if n != "":
        c.label(p, f"{n}", pos="center", color="white" if hot else "ink")


def zigzag(c, p, n, hot=(), step=0.15, r=0.045, up=0.045, angle=0.0, width=0.9, head=True):
    """A fatty acid with n carbon atoms: small discs on a zigzag. p is carbon 1, the acid end; `head` draws its two oxygen
    atoms as one open disc. Gives back the places of the carbon atoms."""
    a = math.radians(angle)
    e, f = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    at = [np.asarray(p, float) + k * step * e + (up if k % 2 else -up) * f for k in range(n)]
    c.path([tuple(q) for q in at], color="ink", width=width, layer=3)
    for k, q in enumerate(at):
        on = k + 1 in hot
        c.circle(tuple(q), r, n=20, fill="accent" if on else "white", color="accent" if on else "ink", width=0.7, layer=5)
    if head:
        q = at[0] - 1.05 * step * e + 0.3 * up * f
        c.segment(tuple(at[0]), tuple(q), width=width, layer=3)
        c.circle(tuple(q), 1.25 * r, n=20, fill="ink", color="ink", width=0.7, layer=5)
    return at


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    kw.setdefault("arrow", "->")
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, **kw)


def turn(c, x, y, r, a0, a1, **kw):
    """An arrow round (x, y) from the angle a0 to a1 in degrees; a1 below a0 is clockwise."""
    t = np.radians(np.linspace(a0, a1, 40))
    kw.setdefault("arrow", "->")
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), **kw)


def dioxide(c, p, s=1.0, hot=True, angle=20):
    """One carbon dioxide: a carbon atom between two oxygen atoms."""
    x, y = p
    a = math.radians(angle)
    for k in (-1, 1):
        c.circle((x + k * 0.085 * s * math.cos(a), y + k * 0.085 * s * math.sin(a)), 0.055 * s, n=20, fill="white", color="ink", width=0.7, layer=4)
    c.circle((x, y), 0.058 * s, n=20, fill="accent" if hot else "ink", color="accent" if hot else "ink", width=0.7, layer=5)


def drop(c, p, s=1.0, fill=None):
    """A drop of water, about 0.16 s wide."""
    x, y = p
    pts = [(0, 0.13), (0.045, 0.045), (0.075, -0.02), (0.055, -0.08), (0, -0.1), (-0.055, -0.08), (-0.075, -0.02), (-0.045, 0.045)]
    c.spline([(x + s * a, y + s * b) for a, b in pts], closed=True, fill=fill or tint("water", 0.6), color="water", width=0.9)


def droplet(c, p, r, n=26, fats=9, seed=2):
    """A fat droplet: one layer of phospholipids with their heads outside, and fat inside."""
    x, y = p
    c.circle((x, y), r, n=64, fill=tint("accent", 0.86), color="accent", width=0.8, layer=2)
    for k in range(n):
        a = 2 * math.pi * k / n
        u = np.array([math.cos(a), math.sin(a)])
        q = np.array([x, y]) + (r + 0.03) * u
        c.segment(tuple(q), tuple(np.array([x, y]) + (r - 0.055) * u), width=0.6, layer=3)
        c.circle(tuple(q), 0.028, n=14, fill="white", color="ink", width=0.6, layer=4)
    rs, put = np.random.RandomState(seed), []
    for _ in range(4000):
        if len(put) >= fats:
            break
        a, b = rs.uniform(-r, r, 2)
        if math.hypot(a, b) < r - 0.17 and all(math.hypot(a - i, b - j) > 0.19 for i, j in put):
            put.append((a, b))
            fat(c, (x + a, y + b), 0.55, rs.uniform(0, 360))


def fat(c, p, s=1.0, angle=0.0, color="accent"):
    """A triacylglycerol: a short bar (glycerol) with three tails."""
    a = math.radians(angle)
    e, f = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = np.asarray(p, float)
    c.path([tuple(p - 0.11 * s * f - 0.12 * s * e), tuple(p + 0.11 * s * f - 0.12 * s * e)], color=color, width=1.6 * s + 0.4, layer=5)
    for k in (-1, 0, 1):
        pts = [p + (k * 0.1 * s + (0.018 * s if i % 2 else -0.018 * s)) * f + (-0.12 + 0.055 * i) * s * e for i in range(7)]
        c.path([tuple(q) for q in pts], color=color, width=0.8, layer=5)


def hexagon(c, p, r=0.12, **kw):
    x, y = p
    c.path([(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], closed=True, **kw)


def benzene(c, p, r=0.17):
    """A benzene ring, one corner to the right: draw the chain from there."""
    x, y = p
    c.path([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], closed=True, fill=tint("accent", 0.8), color="ink", width=1.0, layer=4)
    c.circle((x, y), 0.6 * r, n=32, color="ink", width=0.8, layer=5)
