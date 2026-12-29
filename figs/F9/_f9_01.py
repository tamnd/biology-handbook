"""Helpers shared by the figures of F9, Chapter 1, "Healers, farmers and hunters"."""

import csv
import math
import os

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
WATER = tint("muted", 0.72)
DARK = tint("ink", 0.25)
PALE = tint("ink", 0.9)
GREY = tint("ink", 0.72)
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def table(name):
    """The rows of one file of the data set F9/bowhead-estimates, as dictionaries."""
    path = os.path.join(_ROOT, "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "bowhead-estimates", "extract", name)
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def words(c, x, y, lines, step, color="mutedtext", size="footnotesize", pos="center"):
    """Lines of text, one below the other, centred in height on y."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos=pos, size=size, color=color)


def box(c, x, y, wd, ht, lines, step, color="muted", fill="white", ink="ink", width=1.0):
    """A box centred on (x, y) with lines of text in it."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.12, color=color, fill=fill, width=width)
    words(c, x, y, lines, step, color=ink)


def frame(c, x0, x1, y0, y1, x=None, y=None, drop=0.3, lift=0.13, **kw):
    """The frame of a plot with its names in words: x below the axis, in the middle, and y above the axis. `drop` and
    `lift` are shares of the height of the plot."""
    ph.plot_frame(c, x0, x1, y0, y1, x=None, y=None, **kw)
    if x:
        c.text(((x0 + x1) / 2, y0 - drop * (y1 - y0)), "\\strut " + x, pos="center", size="footnotesize")
    if y:
        c.text((x0, y1 + lift * (y1 - y0)), "\\strut " + y, pos="right", size="footnotesize")


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


class Pen:
    """Draws in the units of one thing: the origin at (x, y), the scale s, turned by a degrees."""

    def __init__(self, c, x, y, s, a=0.0):
        self.c, self.x, self.y, self.s, self.a = c, x, y, s, math.radians(a)

    def at(self, p):
        u, v = p[0] * math.cos(self.a) - p[1] * math.sin(self.a), p[0] * math.sin(self.a) + p[1] * math.cos(self.a)
        return (self.x + self.s * u, self.y + self.s * v)

    def shape(self, pts, fill="white", color="ink", width=0.9):
        self.c.spline([self.at(p) for p in pts], color=color, width=width, closed=True, fill=fill)

    def poly(self, pts, fill="white", color="ink", width=0.9):
        self.c.polygon([self.at(p) for p in pts], fill=fill, color=color, width=width)

    def line(self, p, q, color="ink", width=0.9):
        self.c.segment(self.at(p), self.at(q), color=color, width=width)

    def curve(self, pts, color="ink", width=0.9):
        self.c.spline([self.at(p) for p in pts], color=color, width=width)

    def dot(self, p, r, fill="ink", color="ink", width=0.8):
        self.c.circle(self.at(p), r * self.s, color=color, width=width, fill=fill)


def bowhead(c, x, y, s, a=0.0):
    """A bowhead whale from the side, head to the right, about 11 units long: the high crown with the blowhole, the dip
    of the neck, the round back without a fin, the arched mouth and the white chin."""
    p = Pen(c, x, y, s, a)
    p.poly([(-4.5, 0.2), (-5.3, 0.75), (-6.1, 1.0), (-5.75, 0.25), (-6.0, -0.55), (-5.2, -0.25), (-4.5, -0.1)], fill=DARK)
    p.shape([(5.0, 0.05), (4.5, 0.75), (3.6, 1.35), (2.75, 1.5), (1.95, 1.12), (0.9, 1.42), (-0.7, 1.45), (-2.4, 0.95),
             (-3.8, 0.42), (-4.7, 0.18), (-4.7, -0.12), (-3.5, -0.45), (-2.0, -1.1), (0.0, -1.55), (1.8, -1.7),
             (3.4, -1.5), (4.6, -0.8)], fill=DARK)
    p.shape([(4.7, -0.25), (4.05, -0.1), (3.2, -0.35), (2.75, -0.85), (3.2, -1.3), (4.05, -1.05)], fill="white", width=0.6)
    p.curve([(4.93, 0.05), (4.2, 0.42), (3.2, 0.42), (2.4, -0.05), (2.05, -0.65)], color="white", width=0.9)
    p.dot((1.72, -0.62), 0.09, fill="white", color="white", width=0.4)
    p.shape([(1.0, -1.05), (0.1, -2.0), (-0.75, -2.45), (-0.7, -2.0), (-0.1, -1.1), (0.5, -0.8)], fill=DARK, color="white",
            width=0.7)


def tail(c, x, y, s, fill=DARK, color="ink"):
    """The flukes of a whale above the water, seen from behind."""
    p = Pen(c, x, y, s)
    p.poly([(-0.2, 0.0), (-0.13, 0.55), (-0.3, 0.8), (-0.75, 0.9), (-1.25, 1.35), (-0.85, 1.38), (-0.35, 1.25), (0, 1.05),
            (0.35, 1.25), (0.85, 1.38), (1.25, 1.35), (0.75, 0.9), (0.3, 0.8), (0.13, 0.55), (0.2, 0.0)], fill=fill, color=color)


def small_whale(c, x, y, s, a=90.0):
    """A whale from above, as a sign on a map; it swims in the direction a."""
    p = Pen(c, x, y, s, a)
    p.shape([(1.0, 0), (0.75, 0.2), (0.3, 0.28), (-0.3, 0.2), (-0.85, 0.05), (-0.85, -0.05), (-0.3, -0.2), (0.3, -0.28),
             (0.75, -0.2)], fill=DARK, width=0.5)
    p.poly([(-0.8, 0), (-1.15, 0.3), (-1.02, 0), (-1.15, -0.3)], fill=DARK, width=0.5)


def waves(c, x0, x1, y, n, h=0.08, color="muted", width=0.9):
    pts = [(x0 + (x1 - x0) * k / (4 * n), y + h * (0, 1, 0, -1)[k % 4]) for k in range(4 * n + 1)]
    c.spline(pts, color=color, width=width)


def ant(c, x, y, s, a=0.0):
    p = Pen(c, x, y, s, a)
    for u in (-0.25, 0.0, 0.25):
        p.line((u * 0.6, 0), (u * 2.2, 0.55), width=0.6)
        p.line((u * 0.6, 0), (u * 2.2, -0.55), width=0.6)
    p.dot((-0.6, 0), 0.32)
    p.dot((0, 0), 0.17)
    p.dot((0.42, 0), 0.22)


def person(c, x, y, s, side=1):
    """A small figure in a long coat, without features."""
    p = Pen(c, x, y, s)
    p.line((-0.14, 0), (-0.12, 0.35), width=1.6)
    p.line((0.14, 0), (0.12, 0.35), width=1.6)
    p.poly([(-0.3, 0.28), (0.3, 0.28), (0.2, 1.05), (-0.2, 1.05)], fill=DARK)
    p.line((0.1 * side, 0.92), (0.5 * side, 1.12), width=1.5)
    p.dot((0, 1.26), 0.21, fill=DARK)
