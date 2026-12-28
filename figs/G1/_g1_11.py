"""Helpers shared by the figures of G1, Chapter 11, "Mutation"."""

import math

from _g1_01 import bar, w  # noqa: F401
from bhb.figlib import tint

CODE = "G1"


def primrose(c, x, y, s=1.0, colour="ink", big=False):
    """An evening primrose plant rooted at (x, y): a short stem with a rosette of leaves and one open four-petal
    flower on top. A big plant is the broad-leaved new form; the ordinary plant is narrow and smaller."""
    h = (1.25 if big else 0.95) * s
    c.segment((x, y), (x, y + h), color="muted", width=1.2)
    spread = (0.42 if big else 0.26) * s
    for dx, ly in ((-spread, 0.30), (spread, 0.30), (-spread * 0.8, 0.12), (spread * 0.8, 0.12)):
        leaf = [(x, y + ly * s), (x + dx, y + (ly + 0.14) * s), (x + dx * 1.15, y + ly * s),
                (x + dx * 0.6, y + (ly - 0.08) * s)]
        c.spline(leaf, color=colour, width=0.9, closed=True, fill=None)
    r = (0.3 if big else 0.2) * s
    for a in range(0, 360, 90):
        px = x + r * math.cos(math.radians(a + 45))
        py = (y + h) + r * math.sin(math.radians(a + 45))
        c.circle((px, py), r * 0.62, color=colour, width=1.0, fill="white")
    c.circle((x, y + h), r * 0.4, color=colour, width=1.0, fill=tint("ink", 0.4))


def dna_row(c, x0, y, letters, changed=None, colour="ink"):
    """A short DNA strip drawn as a ladder: `letters` placed along a backbone at (x0, y), one letter per step of 0.5.
    If `changed` is an index, that rung's letter is drawn in the accent colour."""
    step = 0.5
    n = len(letters)
    c.segment((x0 - 0.1, y + 0.32), (x0 + (n - 1) * step + 0.1, y + 0.32), color="muted", width=1.0)
    c.segment((x0 - 0.1, y - 0.32), (x0 + (n - 1) * step + 0.1, y - 0.32), color="muted", width=1.0)
    for i, ch in enumerate(letters):
        lx = x0 + i * step
        rung = "accent" if i == changed else "light"
        # the rung is broken round its letter, so that the letter does not stand on a line
        c.segment((lx, y - 0.32), (lx, y - 0.19), color=rung, width=1.0)
        c.segment((lx, y + 0.19), (lx, y + 0.32), color=rung, width=1.0)
        c.text((lx, y), ch, pos="center", size="footnotesize",
               color="accent" if i == changed else colour, math=False)


def worm(c, x, y, s=1.0, colour="ink", coiled=False):
    """A small worm centred at (x, y): a smooth S-curve if ordinary, a tight coil if a movement mutant."""
    if coiled:
        pts = [(x + 0.28 * s * math.cos(math.radians(t)), y + 0.28 * s * math.sin(math.radians(t)))
               for t in range(0, 320, 20)]
    else:
        pts = [(x - 0.45 * s + 0.11 * s * i, y + 0.14 * s * math.sin(i * 0.9)) for i in range(9)]
    c.spline(pts, color=colour, width=1.3)


def dish(c, x, y, r, dots, colour="ink", dotcol="ink"):
    """A culture dish: a circle at (x, y) with `dots` a list of (dx, dy) colony positions inside."""
    c.circle((x, y), r, color=colour, width=1.0, fill="white")
    for dx, dy in dots:
        c.point((x + dx, y + dy), color=dotcol, r=1.3)
