"""Helpers shared by the figures of B1, Chapter 14, "When microbes harm". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.91)
RED = tint("accent", 0.15)
SHADE = tint("accent", 0.80)
SKIN = tint("membrane", 0.60)
BODY = tint("rna", 0.80)
SLIME = tint("water", 0.80)
DROP = tint("water", 0.25)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def rod(x, y, long, wide, angle=0.0, n=14):
    """The outline of a rod with round ends, `long` from tip to tip."""
    r = wide / 2
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    right = np.stack([long / 2 - r + r * np.cos(t), r * np.sin(t)], axis=1)
    return sh.place(np.vstack([right, -right]), (x, y), angle)


def microbe(c, x, y, angle=0.0, long=0.26, wide=0.11, fill=RED):
    c.polygon(rod(x, y, long, wide, angle), fill=fill, color="ink", width=0.7)


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def box(c, x0, y0, x1, y1, fill="white", color="ink", width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)


def drop(c, x, y, r=0.05, fill=DROP):
    """A drop with its tip up."""
    t = np.linspace(-1.15 * math.pi, 0.15 * math.pi, 18)
    c.polygon([*np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), (x, y + 2.0 * r)], fill=fill, color=None)


def basin(c, x, y, wide=0.5, high=0.15):
    """A wide basin with its foot at y."""
    a = wide / 2
    c.polygon([(x - a, y + high), (x - 0.62 * a, y), (x + 0.62 * a, y), (x + a, y + high)], fill="white", color="ink", width=1.0)
    c.polygon(oval(x, y + high, a, 0.10 * wide), fill="white", color="ink", width=1.0)
    c.polygon(oval(x, y + high - 0.004, 0.84 * a, 0.07 * wide), fill=tint("water", 0.72), color=None)


def person(c, x, y, high=0.6, fill=GREY, width=0.8):
    """A plain figure of a person who stands at (x, y)."""
    s = high
    body = sh.spline([(-0.10, 0), (-0.12, 0.40), (-0.17, 0.62), (-0.10, 0.76), (0.10, 0.76), (0.17, 0.62), (0.12, 0.40), (0.10, 0)], 6)
    c.polygon(sh.place(body, (x, y), 0, s), fill=fill, color="ink", width=width)
    c.circle((x, y + 0.88 * s), 0.10 * s, fill=fill, color="ink", width=width)


def bar(c, x, y, high=0.3, wide=0.06):
    """The bar that blocks a road."""
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.02, fill=RED, color="ink", width=0.8)


def cells(c, x0, x1, y0, y1, n=4):
    """A closed sheet of body cells."""
    d = (x1 - x0) / n
    for k in range(n):
        u = x0 + k * d
        c.rounded_rect(u + 0.005, y0, u + d - 0.005, y1, 0.04, fill=BODY, color="ink", width=0.8)
        c.circle((u + d / 2, y0 + 0.38 * (y1 - y0)), min(0.06, 0.28 * d), fill=tint("rna", 0.5), color=None)


def antibody(c, x, y, angle=0.0, s=0.10, color="protein"):
    """A Y: its foot at (x, y), its arms upward for angle 0."""
    for pts in (((0, 0), (0, 0.55)), ((0, 0.55), (-0.42, 1.0)), ((0, 0.55), (0.42, 1.0))):
        c.path(sh.place(np.array(pts) * s, (x, y), angle), color=color, width=1.6)
