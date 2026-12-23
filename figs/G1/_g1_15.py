"""Helpers shared by the figures of G1, Chapter 15, "Many genes"."""

import math

from _g1_01 import bar, w  # noqa: F401
from bhb.figlib import tint

CODE = "G1"

# colour of a wheat grain by its share of red: dark red is the accent, white is white.
DARK = "accent"


def shade(frac):
    """A grain colour from its share of red, frac in 0..1. frac 1 is dark red, frac 0 is white."""
    if frac <= 0.02:
        return "white"
    return tint("accent", round(1 - frac, 2))


def wheat_ear(c, x, y, frac, s=1.0, outline="ink"):
    """A stylised wheat ear rooted at (x, y): a short stalk with pairs of grains up its length, each grain an
    oval filled by the shade for `frac` (1 dark red, 0 white)."""
    fill = shade(frac)
    top = y + 1.25 * s
    c.segment((x, y), (x, top), color="muted", width=1.0)
    for k in range(5):
        gy = y + 0.28 * s + 0.22 * s * k
        for side in (-1, 1):
            cx = x + side * 0.13 * s
            pts = [(cx + 0.11 * s * math.cos(math.radians(t)), gy + 0.17 * s * math.sin(math.radians(t)))
                   for t in range(0, 360, 30)]
            c.spline(pts, color=outline, width=0.8, closed=True, fill=fill)


def gauss(x0, x1, mean, sd, peak, n=80):
    """A list of points on a bell curve from x0 to x1, with the given mean, spread and peak height."""
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = peak * math.exp(-0.5 * ((x - mean) / sd) ** 2)
        pts.append((x, y))
    return pts
