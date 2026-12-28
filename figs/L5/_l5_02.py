"""Helpers shared by the figures of L5, Chapter 2, "The notebook".

Every canvas is drawn in inches, so a length in a program is a length on paper. A bird is drawn once in its own units, about
one unit long, head to the right, and placed with a `Pen`. `sheet` draws the page of the running notebook of Volume L5."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

BROWN = "membrane"         # sparrows, wood
GREEN = "plastid"          # leaves
BLUE = "water"             # sky, pigeons
RED = "accent"             # the red line on the page
TILE = "rna"               # roof tiles, legs of the pigeon
PAPER = tint("membrane", 0.93)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        if one:
            c.text((x, y - LINE * k), "\\strut " + one, **kw)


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

    def disc(self, x, y, r, fill="ink", color=None, width=0.5, n=12):
        self.c.polygon(self.put(ellipse(r, r, n=n, x=x, y=y)), fill=fill, color=color, width=width)


def sparrow(c, x, y, s, mirror=False, plain=False):
    """A tree sparrow on a perch at (x, y): brown cap, pale cheek with a black spot, short thick bill."""
    p = Pen(c, x, y, s, mirror=mirror)
    p.line([(-0.02, 0.16), (-0.02, 0.0)], width=0.7)
    p.line([(0.08, 0.16), (0.08, 0.0)], width=0.7)
    p.poly([(-0.26, 0.3), (-0.62, 0.12), (-0.58, 0.03), (-0.2, 0.18)], fill=tint(BROWN, 0.25))
    p.blob([(-0.3, 0.24), (-0.2, 0.42), (0.02, 0.58), (0.2, 0.62), (0.3, 0.44), (0.24, 0.22), (0.05, 0.12), (-0.18, 0.14)],
           fill=tint(BROWN, 0.82))
    p.blob([(-0.42, 0.18), (-0.24, 0.44), (0.02, 0.54), (0.12, 0.42), (-0.04, 0.26), (-0.26, 0.18)], fill=tint(BROWN, 0.35))
    p.line([(-0.3, 0.26), (0.0, 0.38)], width=0.5)
    p.line([(-0.24, 0.35), (0.02, 0.46)], width=0.5)
    p.blob(ellipse(0.17, 0.155, n=14, x=0.22, y=0.68), fill="white" if not plain else tint(BROWN, 0.6))
    if not plain:
        p.poly([(0.06, 0.72), (0.09, 0.79), (0.17, 0.835), (0.27, 0.835), (0.35, 0.78), (0.38, 0.72), (0.24, 0.735)], fill=tint(BROWN, 0.05))
        p.disc(0.17, 0.645, 0.042)
        p.poly([(0.38, 0.67), (0.3, 0.63), (0.28, 0.54), (0.36, 0.58)], fill="ink", width=0.4)
    p.disc(0.29, 0.715, 0.02)
    p.poly([(0.38, 0.73), (0.5, 0.68), (0.38, 0.64)], fill=tint("ink", 0.25), width=0.5)


def pigeon(c, x, y, s, mirror=False):
    """A feral pigeon that stands at (x, y): grey, two dark bars on the wing, a small head."""
    p = Pen(c, x, y, s, mirror=mirror)
    p.line([(-0.04, 0.16), (-0.04, 0.0)], color=TILE, width=0.9)
    p.line([(0.07, 0.16), (0.07, 0.0)], color=TILE, width=0.9)
    p.poly([(-0.36, 0.3), (-0.68, 0.16), (-0.66, 0.06), (-0.28, 0.16)], fill=tint("ink", 0.45))
    p.blob([(-0.42, 0.22), (-0.22, 0.42), (0.08, 0.52), (0.24, 0.62), (0.34, 0.42), (0.26, 0.2), (0.0, 0.11), (-0.26, 0.13)],
           fill=tint("ink", 0.62))
    p.blob([(-0.48, 0.2), (-0.24, 0.4), (0.04, 0.46), (0.14, 0.32), (-0.06, 0.2), (-0.3, 0.17)], fill=tint("ink", 0.75))
    p.line([(-0.2, 0.19), (-0.13, 0.4)], width=1.1)
    p.line([(-0.08, 0.2), (-0.01, 0.42)], width=1.1)
    p.blob([(0.2, 0.52), (0.18, 0.72), (0.26, 0.83), (0.37, 0.8), (0.4, 0.7), (0.36, 0.56)], fill=tint("ink", 0.45))
    p.disc(0.33, 0.74, 0.022, fill="white", color="ink", width=0.4)
    p.poly([(0.4, 0.745), (0.51, 0.69), (0.4, 0.68)], fill="ink", width=0.4)


def pencil(c, x, y, s, angle):
    p = Pen(c, x, y, s, angle)
    p.poly([(-0.5, -0.035), (0.36, -0.035), (0.36, 0.035), (-0.5, 0.035)], fill=tint(TILE, 0.35))
    p.poly([(0.36, -0.035), (0.5, 0.0), (0.36, 0.035)], fill=tint(BROWN, 0.7))
    p.poly([(0.46, -0.01), (0.5, 0.0), (0.46, 0.01)], fill="ink", width=0.3)
    p.poly([(-0.58, -0.035), (-0.5, -0.035), (-0.5, 0.035), (-0.58, 0.035)], fill=tint("ink", 0.6))


def sheet(c, x0, y0, x1, y1, rules=(), split=None):
    """One page of the running notebook: cream paper, a rule at each height in `rules`, and the red line between SEEN and
    GUESS at `split=(x, top, bottom)`."""
    c.polygon([(x0 + 0.04, y0 - 0.04), (x1 + 0.04, y0 - 0.04), (x1 + 0.04, y1 - 0.04), (x0 + 0.04, y1 - 0.04)], fill=tint("ink", 0.7), color=None)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=PAPER, color="ink", width=0.9)
    for y in rules:
        c.segment((x0, y), (x1, y), color="muted", width=0.7)
    if split:
        c.segment((split[0], split[1]), (split[0], split[2]), color=RED, width=1.2)


def mark(c, x, y, k, r=0.095):
    """A numbered mark: a filled disc with a white number."""
    c.circle((x, y), r, color=None, fill="accent", n=30)
    c.text((x, y), f"\\textbf{{{k}}}", color="white")


def scrawl(c, x0, x1, y, rows, step=0.07, color="muted", width=0.7, last=0.6):
    """Rows of small waves that stand for writing on a small drawn page."""
    for k in range(rows):
        end = x0 + (x1 - x0) * (last if k == rows - 1 else 1)
        t = np.linspace(x0, end, 26)
        c.path(np.stack([t, y - step * k + 0.008 * np.sin((t - x0) * 95 + k)], axis=1), color=color, width=width)
