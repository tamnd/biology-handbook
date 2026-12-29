"""Helpers shared by the figures of B1, Chapter 15, "Antibiotics and vaccines". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
LAWN = tint("muted", 0.62)
WOOD = tint("membrane", 0.74)
LIGHT = tint("membrane", 0.86)
AGAR = tint("membrane", 0.90)
GREEN = tint("plastid", 0.05)
SHADE = tint("accent", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def rod(x, y, long, wide, angle=0.0, n=40):
    """The outline of a rod with round ends, `long` from tip to tip."""
    r = wide / 2
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    right = np.stack([long / 2 - r + r * np.cos(t), r * np.sin(t)], axis=1)
    return sh.place(np.vstack([right, -right]), (x, y), angle)


def drug(c, x, y, r=0.05, fill="accent"):
    """A small triangle: a molecule of penicillin."""
    c.polygon([(x - r, y - 0.7 * r), (x + r, y - 0.7 * r), (x, y + r)], fill=fill, color="white", width=0.4)


def scatter(n, inside, least, seed, box):
    """n points in the box with a least distance, where inside(x, y) holds."""
    rs = sh.rng("b1-15", seed)
    out = []
    for _ in range(60000):
        if len(out) == n:
            break
        p = (rs.uniform(box[0], box[1]), rs.uniform(box[2], box[3]))
        if inside(*p) and all(math.dist(p, q) >= least for q in out):
            out.append(p)
    return out


def dish(c, x, y, r, fill="white"):
    c.circle((x, y), r, fill="white", color="ink", width=1.1)
    c.circle((x, y), r - 0.035, fill=fill, color="muted", width=0.5)


def crowd(c, x, y, r, pale, dark, seed, size=0.036):
    """A dish with pale (sensitive) and dark (resistant) cells. The dark ones keep their places."""
    dish(c, x, y, r)
    room = r - 0.035 - size - 0.02
    pts = scatter(pale + dark, lambda a, b: math.hypot(a - x, b - y) < room, 2.25 * size, seed, (x - r, x + r, y - r, y + r))
    for k, p in enumerate(pts):
        c.circle(p, size, fill="ink" if k < dark else PALE, color="ink" if k < dark else "muted", width=0.5)


def syringe(c, x, y, long=0.80, angle=35.0):
    def at(*pts):
        return sh.place(np.array(pts, float), (x, y), angle)
    h = long / 2
    c.polygon(at((-h * 0.45, -0.075), (h * 0.45, -0.075), (h * 0.45, 0.075), (-h * 0.45, 0.075)), fill="white", color="ink", width=1.0)
    c.polygon(at((-h * 0.05, -0.06), (h * 0.44, -0.06), (h * 0.44, 0.06), (-h * 0.05, 0.06)), fill="accent", color=None)
    c.path(at((h * 0.45, 0), (h, 0)), color="ink", width=1.0)
    c.path(at((-h * 0.05, 0), (-h * 0.85, 0)), color="ink", width=1.4)
    c.path(at((-h * 0.85, -0.07), (-h * 0.85, 0.07)), color="ink", width=1.6)
    c.path(at((-h * 0.45, -0.11), (-h * 0.45, 0.11)), color="ink", width=1.4)
