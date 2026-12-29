"""Helpers shared by the figures of A2, Chapter 13, "Digestion". One unit of a drawing is one inch on the page."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A2"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
# One meaning each, as in the shared body of this volume.
GUT = tint("rna", 0.72)
LINING = tint("rna", 0.86)
LIVER = tint("rna", 0.50)
BLOOD = tint("energy", 0.45)
VEIN = tint("dna", 0.50)
NERVE = tint("wall", 0.40)
SKIN = tint("membrane", 0.90)
BONE = tint("membrane", 0.72)
MEAT = tint("energy", 0.60)
JUICE = tint("water", 0.80)
SLIME = tint("water", 0.62)
FAT = tint("membrane", 0.74)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def curve(pts, n=160, closed=False):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(pts, 24, closed=closed)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def hexagon(c, x, y, r=0.075, fill=FAT):
    """A sugar."""
    a = np.radians(np.arange(0, 360, 60))
    c.polygon(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), fill=fill, color="ink", width=0.9)


def sodium(c, x, y, r=0.042):
    c.circle((x, y), r, fill="ink", color=None)


def nervecell(c, x, y, r=0.035, lit=False):
    c.circle((x, y), r * (1.35 if lit else 1), fill="accent" if lit else NERVE, color="ink", width=0.5)
