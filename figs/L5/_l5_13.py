"""Helpers shared by the figures of L5, Chapter 13, "Counting what hides".

Every canvas is drawn in inches, so a length in a program is a length on paper. A red bead is dark and a white bead is
light with an outline, so that the two also differ in print without colour."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

RED = "rna"                # the marked beads
BROWN = "membrane"
GREEN = "plastid"
BLUE = "water"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def say(c, x, y, words, **kw):
    c.text((x, y), "\\strut " + words, **kw)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        if one:
            say(c, x, y - LINE * k, one, **kw)


def ellipse(a, b, n=30, x=0.0, y=0.0):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


class Pen:
    """A pen for one thing: it puts points in the units of the thing onto the canvas."""

    def __init__(self, c, x, y, s, angle=0.0, mirror=False):
        self.c, self.x, self.y, self.s, self.angle, self.mirror = c, x, y, s, angle, mirror

    def put(self, pts):
        return sh.place(np.asarray(pts, dtype=float), (self.x, self.y), self.angle, self.s, self.mirror)

    def poly(self, pts, fill=None, color="ink", width=0.6):
        self.c.polygon(self.put(pts), fill=fill, color=color, width=width)

    def blob(self, pts, fill=None, color="ink", width=0.6):
        self.c.spline(self.put(pts), closed=True, fill=fill, color=color, width=width)

    def line(self, pts, color="ink", width=0.6):
        self.c.path(self.put(pts), color=color, width=width)

    def curve(self, pts, color="ink", width=0.6):
        self.c.spline(self.put(pts), color=color, width=width)

    def disc(self, x, y, r, fill="ink", color=None, width=0.5, n=16):
        self.c.polygon(self.put(ellipse(r, r, n=n, x=x, y=y)), fill=fill, color=color, width=width)


def bead(c, x, y, r, red=False):
    c.circle((x, y), r, color="ink", width=0.6, fill=RED if red else "white", n=24)


def jar(c, x, y, wide, high, width=1.1):
    """An open glass jar; (x, y) is the middle of its floor."""
    a, n, t = wide / 2, 0.74 * wide / 2, high
    r = 0.12 * wide
    turn = np.radians(np.linspace(0, 90, 7))
    left = [(x - n - 0.03 * wide, y + t), (x - n, y + t - 0.03 * high), (x - n, y + 0.88 * t), (x - a, y + 0.74 * t), (x - a, y + r)]
    floor = [(x - a + r - r * np.cos(q), y + r - r * np.sin(q)) for q in turn]
    half = left + floor
    pts = half + [(2 * x - p, q) for p, q in reversed(half)]
    c.polygon(pts, fill=tint(BLUE, 0.92), color=None)
    c.path(pts, color="ink", width=width)
    c.polygon(ellipse(n + 0.03 * wide, 0.035 * high, x=x, y=y + t), fill="white", color="ink", width=width * 0.8)


def fish(c, x, y, s, mirror=False, angle=0.0, fill=None):
    """A fish of the carp kind, about one unit long, head to the right."""
    p = Pen(c, x, y, s, angle=angle, mirror=mirror)
    f = fill or tint(BROWN, 0.35)
    p.poly([(-0.3, 0.03), (-0.52, 0.19), (-0.46, 0.0), (-0.52, -0.19), (-0.3, -0.03)], fill=f)
    p.poly([(-0.14, 0.14), (-0.04, 0.27), (0.12, 0.2), (0.14, 0.14)], fill=f)
    p.poly([(-0.06, -0.12), (-0.14, -0.24), (0.04, -0.15)], fill=f)
    p.blob([(-0.34, 0.03), (-0.1, 0.15), (0.14, 0.17), (0.36, 0.08), (0.45, 0.0), (0.36, -0.07), (0.14, -0.15), (-0.1, -0.13), (-0.34, -0.03)], fill=f)
    p.curve([(0.24, 0.13), (0.19, 0.0), (0.24, -0.11)])
    p.disc(0.33, 0.04, 0.026)


def person(c, x, y, s, coat, mirror=False, point=False, book=False):
    """A person who stands at (x, y), about one unit high, turned to the right."""
    p = Pen(c, x, y, s, mirror=mirror)
    dark = tint("ink", 0.25)
    for a in (-0.075, 0.03):
        p.poly([(a, 0.42), (a + 0.085, 0.42), (a + 0.075, 0.03), (a + 0.005, 0.03)], fill=dark)
        p.poly([(a - 0.005, 0.03), (a + 0.12, 0.03), (a + 0.11, 0.0), (a - 0.005, 0.0)], fill="ink")
    p.blob([(-0.1, 0.4), (-0.13, 0.62), (-0.1, 0.78), (0.0, 0.82), (0.1, 0.78), (0.13, 0.62), (0.12, 0.4), (0.0, 0.38)], fill=coat)
    p.poly([(-0.03, 0.8), (0.04, 0.8), (0.04, 0.87), (-0.03, 0.87)], fill=tint(BROWN, 0.55))
    p.blob(ellipse(0.07, 0.085, n=14, x=0.015, y=0.93), fill=tint(BROWN, 0.55))
    p.blob([(-0.066, 0.92), (-0.06, 1.0), (0.01, 1.03), (0.08, 0.985), (0.03, 0.975), (-0.02, 0.95), (-0.045, 0.9)], fill="ink")
    if point:
        p.poly([(0.0, 0.76), (0.02, 0.69), (0.36, 0.76), (0.36, 0.80)], fill=coat)
        p.blob(ellipse(0.035, 0.022, n=10, x=0.39, y=0.785), fill=tint(BROWN, 0.55), width=0.5)
    if book:
        p.poly([(0.0, 0.74), (0.05, 0.71), (0.12, 0.57), (0.27, 0.6), (0.27, 0.55), (0.1, 0.51), (0.05, 0.53)], fill=coat)
        p.poly([(0.2, 0.55), (0.37, 0.66), (0.39, 0.63), (0.22, 0.52)], fill="white", width=0.8)
