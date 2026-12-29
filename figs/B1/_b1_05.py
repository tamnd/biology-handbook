"""Helpers shared by the figures of B1, Chapter 5, "How microbes feed". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)

# The colours of the jar: what an eye sees through the glass.
BLACK = tint("ink", 0.12)
GREEN = tint("plastid", 0.30)
PURPLE = tint("protein", 0.35)
RUST = tint("rna", 0.25)
MUD = tint("membrane", 0.55)
TOP = tint("membrane", 0.76)
WATER = tint("plastid", 0.78)
CLEAR = tint("water", 0.84)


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
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def rod(x, y, long, wide, angle=0.0, n=14):
    """The outline of a rod with round ends, `long` from tip to tip."""
    r = wide / 2
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    right = np.stack([long / 2 - r + r * np.cos(t), r * np.sin(t)], axis=1)
    return sh.place(np.vstack([right, -right]), (x, y), angle)


def tails(c, x, y, angle, long, color="ink", width=0.8, n=3):
    """Flagella that leave the rear end of a rod at (x, y)."""
    u = np.linspace(0, 1, 16)
    for k in range(n):
        v = (k - (n - 1) / 2) * 0.10 * u ** 0.7 + 0.025 * np.sin(2 * math.pi * 2 * u)
        c.spline(sh.place(np.stack([-u * long, v], axis=1), (x, y), angle), color=color, width=width)


def jar(c, x, y, wide, high, layers, lid=True, room=0.10):
    """A clear jar with its middle at x and its foot at y. layers: (part of the height of the filling, colour), from the bottom up.
    Returns the heights of the borders between the layers."""
    x0, x1 = x - wide / 2, x + wide / 2
    top = y + high * (1 - room)
    at, ys = y + 0.02, [y + 0.02]
    total = sum(p for p, _ in layers)
    for p, fill in layers:
        up = at + (top - y - 0.02) * p / total
        c.polygon([(x0 + 0.02, at), (x1 - 0.02, at), (x1 - 0.02, up), (x0 + 0.02, up)], fill=fill, color=None)
        at = up
        ys.append(at)
    c.path([(x0, y + high), (x0, y), (x1, y), (x1, y + high)], color="ink", width=1.3)
    if lid:
        c.rounded_rect(x0 - 0.04, y + high + 0.015, x1 + 0.04, y + high + 0.085, 0.02, fill="white", color="ink", width=1.0)
    return ys


def tri(c, x, y, r, fill="ink", color="white", width=0.5):
    """A small triangle: hydrogen sulfide."""
    c.polygon([(x - r, y - 0.7 * r), (x + r, y - 0.7 * r), (x, y + r)], fill=fill, color=color, width=width)


def dot(c, x, y, r=0.032, fill="white", color="ink", width=0.8):
    """A small round dot: oxygen."""
    c.circle((x, y), r, fill=fill, color=color, width=width)


def pair(c, x, y, r=0.032, color="ink", fill="white", width=0.8):
    """Two dots that touch: hydrogen gas."""
    for u in (-r, r):
        c.circle((x + u, y), r, fill=fill, color=color, width=width)
