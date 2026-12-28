"""Helpers shared by the figures of L5, Chapter 12, "A fair sample".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

WOOD = "membrane"          # wood, soil, walls
GREEN = "plastid"          # leaves and grass
BLUE = "water"             # water, sky


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(np.asarray(pts, dtype=float), (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def ellipse(a, b, x=0.0, y=0.0, n=30):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def rosette(c, x, y, r, fill=None, color="ink", turn=0.0, width=0.5):
    """A low plant seen from above: seven leaves in a ring, r from the middle to a tip."""
    for k in range(7):
        a = turn + 360 / 7 * k
        leaf = [(0.0, 0.0), (0.45 * r, 0.17 * r), (0.85 * r, 0.14 * r), (r, 0.0), (0.85 * r, -0.14 * r), (0.45 * r, -0.17 * r)]
        c.polygon(at(leaf, x, y, 1.0, angle=a), fill=fill or tint(GREEN, 0.35), color=color, width=width)
    c.circle((x, y), 0.16 * r, color=color, fill="white", width=width, n=10)


def daisy(c, x, y, s):
    """A daisy from the side, its foot at (x, y), s high."""
    c.segment((x, y), (x, y + 0.75 * s), color=GREEN, width=0.7)
    t = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    r = 0.2 + 0.055 * np.cos(9 * t)
    c.polygon([(x + s * p * np.cos(q), y + 0.78 * s + 0.85 * s * p * np.sin(q)) for p, q in zip(r, t)], fill="white", color="ink", width=0.45)
    c.circle((x, y + 0.78 * s), 0.075 * s, color=None, fill="accent", n=10)


def grass(c, x, y, s, color=GREEN, width=0.7):
    """A tuft of grass, its foot at (x, y)."""
    for q, h in ((-0.42, 0.7), (-0.2, 0.92), (0.02, 1.0), (0.22, 0.88), (0.44, 0.66)):
        c.path([(x, y), (x + 0.35 * q * s, y + 0.55 * h * s), (x + q * s, y + h * s)], color=color, width=width)


def tree(c, x, y, s):
    """A tree, its foot at (x, y), s high."""
    c.polygon(at([(-0.05, 0), (0.05, 0), (0.03, 0.5), (-0.03, 0.5)], x, y, s), fill=tint(WOOD, 0.3), color="ink", width=0.6)
    for a, b, r in ((-0.2, 0.6, 0.17), (0.2, 0.6, 0.17), (0, 0.75, 0.2), (0.0, 0.55, 0.16)):
        c.polygon(at(ellipse(r, r, a, b, 22), x, y, s), fill=tint(GREEN, 0.45), color="ink", width=0.6)


def frame(c, x, y, side, color="accent", width=1.6, fill=None):
    """A square frame with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], fill=fill, color=color, width=width)


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (-1, 1), (1, -1), (1, 1)],
        5: [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}


def die(c, x, y, side, n):
    """The upper face of a die with n pips, its middle at (x, y)."""
    h = side / 2
    c.rounded_rect(x - h, y - h, x + h, y + h, 0.16 * side, color="ink", width=0.8, fill="white")
    for a, b in PIPS[n]:
        c.circle((x + 0.27 * side * a, y + 0.27 * side * b), 0.085 * side, color=None, fill="ink", n=12)


# Trees at least 10 cm thick in the 50 hectares of the forest plot of Barro Colorado Island, census of 1982 [@condit2002],
# from the table BCI of the R package vegan. The first row is the north edge; the columns run from west to east.
GUSTAVIA = [[3, 4, 4, 4, 14, 23, 247, 63, 2, 10], [1, 4, 4, 6, 4, 6, 25, 22, 17, 15], [0, 4, 10, 3, 3, 8, 6, 11, 1, 4],
            [5, 8, 3, 7, 9, 3, 8, 1, 4, 11], [10, 1, 2, 10, 6, 8, 2, 1, 6, 11]]
BROSIMUM = [[2, 6, 3, 0, 5, 5, 1, 5, 2, 4], [3, 3, 4, 4, 4, 2, 5, 5, 2, 4], [4, 4, 2, 0, 2, 4, 3, 8, 2, 6],
            [2, 6, 4, 5, 8, 5, 8, 4, 4, 1], [5, 2, 5, 4, 2, 3, 2, 3, 6, 5]]
assert sum(map(sum, GUSTAVIA)) == 644 and sum(map(sum, BROSIMUM)) == 188

# The mean number of species in 1, 2, ... 50 of these hectares, over all ways to choose them, computed from the same table.
FOREST = [90.8, 121.6, 139.0, 150.7, 159.2, 165.8, 171.1, 175.6, 179.3, 182.6, 185.4, 188.0, 190.3, 192.4, 194.4, 196.1, 197.8,
          199.4, 200.8, 202.2, 203.5, 204.8, 206.0, 207.1, 208.2, 209.2, 210.2, 211.1, 212.0, 212.9, 213.7, 214.6, 215.3, 216.1,
          216.8, 217.5, 218.2, 218.8, 219.4, 220.0, 220.6, 221.2, 221.7, 222.2, 222.7, 223.2, 223.7, 224.1, 224.6, 225.0]
SPECIES, TREES = 225, 21457


def expected(s, n):
    """The mean number of species in n finds out of s equally common ones."""
    return s * (1 - (1 - 1 / s) ** n)
