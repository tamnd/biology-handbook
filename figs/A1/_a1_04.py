"""Helpers shared by the figures of A1, Chapter 4, "Sponges, comb jellies and placozoans".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper. The water and the thing
that a figure is about are in the accent; bodies are in light tints. Only the cut through the comb jelly uses the layer
colours of the volume, because the layers of sponges and placozoans are not shown to be the same as those of others."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

SPONGE = "membrane"        # the brown family of the biology kit
CLEAR = "water"            # the body of a comb jelly
OUTER, MIDDLE, INNER = tint("series1", 0.55), tint("series2", 0.55), tint("series3", 0.55)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(pts, (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def ellipse(a, b, n=36, x=0.0, y=0.0):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


# ------------------------------------------------------------------------------------------------ sponge
def chimney(c, x, y, h, r, fill, lean=0.0, edge=0.8):
    """A chimney of a sponge with its foot at (x, y), its height h and the half width r at the top."""
    tx, ty = x + lean, y + h
    c.polygon([(x - 1.45 * r, y), (tx - r, ty), (tx + r, ty), (x + 1.45 * r, y)], fill=fill, color=None)
    c.segment((x - 1.45 * r, y), (tx - r, ty), color="ink", width=edge)
    c.segment((x + 1.45 * r, y), (tx + r, ty), color="ink", width=edge)
    c.polygon(ellipse(r, 0.38 * r, x=tx, y=ty), fill=fill, color="ink", width=edge)
    c.polygon(ellipse(0.66 * r, 0.24 * r, x=tx, y=ty), fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ comb jelly
def half_width(z, wide=0.41):
    """The half width of the egg-shaped body at the height z, from -0.5 (the mouth) to 0.5 (the organ of balance)."""
    u = np.clip(2 * np.asarray(z, float), -1, 1)
    return wide * np.sqrt(1 - u * u) * (1 + 0.1 * u)


def egg(grow=0.0, n=60):
    """The outline of the body in units of its height; grow moves the edge out."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    z = 0.5 * np.sin(t)
    x = half_width(z) * np.sign(np.cos(t))
    k = 1 + 2 * grow
    return np.stack([x * k, z * k], axis=1)


ROWS = (-90, -45, 0, 45, 90)      # eight rows stand 45 degrees apart; the rows at 135, 180 and 225 are on the far side


def comb_rows(c, x, y, s, rungs=13, color="ink", width=0.9, lo=-0.27, hi=0.41, rows=ROWS, spine=False):
    """The comb rows in view, each a ladder of short bars along a line from pole to pole."""
    for f in rows:
        sn, cs = np.sin(np.radians(f)), np.cos(np.radians(f))
        z = np.linspace(lo, hi, 40)
        mid = np.stack([half_width(z) * sn * 0.9, z], axis=1)
        half = 0.02 + 0.028 * cs
        n = sh.normals(mid)
        if spine:
            c.path(at(mid, x, y, s), color=color, width=0.4)
        for k in np.linspace(1, 38, rungs).astype(int):
            c.segment(at([mid[k] - n[k] * half], x, y, s)[0], at([mid[k] + n[k] * half], x, y, s)[0], color=color, width=width)


def tentacle(c, x, y, s, line, threads=9, side=1, color="ink", width=0.9):
    """A tentacle along a line in units of the body, with fine side threads."""
    p = sh.resample(sh.spline(np.array(line, float), n=12), n=60)
    c.path(at(p, x, y, s), color=color, width=width)
    for k in np.linspace(14, 57, threads).astype(int):
        d = np.array([[0, 0], [0.05 * side, -0.04], [0.075 * side, -0.12]])
        c.path(at(sh.spline(p[k] + d, n=5), x, y, s), color=color, width=0.45)


# ------------------------------------------------------------------------------------------------ the two trees
TIPS = {"sponges": ["sponges"], "combs": ["comb jellies"], "placozoans": ["placozoans"],
        "jellyfish": ["jellyfish", "and corals"], "mirror": ["animals with two", "mirror halves"]}
ORDERS = {"a": ("sponges", "combs", "placozoans", "jellyfish", "mirror"),
          "b": ("combs", "sponges", "placozoans", "jellyfish", "mirror")}


def fork_tree(c, order, x0, x1, top, dy, stem=0.16, width=1.2, names=True, gap=0.05):
    """A tree of five tips in which one tip after the other parts. Gives the forks (x, y) and the heights of the tips."""
    n = len(order)
    ys = [top - dy * k for k in range(n)]
    fy = [0.0] * (n - 1)
    fy[-1] = (ys[-1] + ys[-2]) / 2
    for k in range(n - 3, -1, -1):
        fy[k] = (ys[k] + fy[k + 1]) / 2
    fx = [x0 + stem + (x1 - x0 - stem) * k / (n - 1) for k in range(n - 1)]
    c.segment((x0, fy[0]), (fx[0], fy[0]), width=width)
    for k in range(n - 1):
        low = fy[k + 1] if k < n - 2 else ys[-1]
        c.path([(x1, ys[k]), (fx[k], ys[k]), (fx[k], low), (fx[k + 1] if k < n - 2 else x1, low)], width=width)
    if names:
        for k, t in enumerate(order):
            lines(c, x1 + gap, ys[k] + LINE / 2 * (len(TIPS[t]) - 1), TIPS[t], pos="right")
    return list(zip(fx, fy)), ys
