"""Helpers shared by the figures of F4, Chapter 4, "The unit"."""

import math
import random
import statistics

from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# the three mouse colours, from the fixed series order, so each mouse keeps its colour across the figures
MOUSE = ["series1", "series2", "series3"]


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def mouse(c, cx, cy, s=1.0, color="ink"):
    """A small mouse outline, seen from the side: a body, a head, an ear and a tail, centred near (cx, cy)."""
    c.rounded_rect(cx - 1.0 * s, cy - 0.5 * s, cx + 0.7 * s, cy + 0.5 * s, 0.45 * s, color=color, width=1.1)
    c.circle((cx + 0.95 * s, cy + 0.05 * s), 0.34 * s, color=color, width=1.1)       # head
    c.circle((cx + 0.78 * s, cy + 0.42 * s), 0.16 * s, color=color, width=1.0)       # ear
    c.point((cx + 1.22 * s, cy + 0.12 * s), r=1.0, color=color)                      # eye
    c.spline([(cx - 1.0 * s, cy - 0.1 * s), (cx - 1.7 * s, cy - 0.1 * s),
              (cx - 1.9 * s, cy + 0.3 * s)], color=color, width=0.9)                 # tail


def cells(c, cx, cy, n=12, spread=0.75, color="ink", seed=0, r=1.3):
    """A spray of n small filled dots for the cells measured from one unit, scattered inside a disc at (cx, cy)."""
    for dx, dy in random_points(n, spread, seed):
        c.point((cx + dx, cy + dy), r=r, color=color)


def random_points(n, spread, seed):
    """n points in a disc of radius `spread`: an even spiral, shaken a little, the same at every build."""
    rng = random.Random(seed)
    shake = 0.45 * spread / math.sqrt(n)
    g = 2.399963  # the golden angle, for an even spread
    pts = []
    for k in range(n):
        rad = spread * math.sqrt((k + 0.5) / n)
        ang = (seed * 1.7) + k * g
        pts.append((rad * math.cos(ang) + rng.uniform(-shake, shake), rad * math.sin(ang) + rng.uniform(-shake, shake)))
    return pts


def errorbar(c, x, mean, half, color="ink", cap=0.12, r=2.0):
    """A vertical error bar centred on the mean dot at (x, mean), with a half height `half` and small caps."""
    c.segment((x, mean - half), (x, mean + half), color=color, width=1.1)
    c.segment((x - cap, mean - half), (x + cap, mean - half), color=color, width=1.0)
    c.segment((x - cap, mean + half), (x + cap, mean + half), color=color, width=1.0)
    c.point((x, mean), r=r, color=color)


# the worked example of section 5: the mean of the cells of each mouse, three treated mice and three dummy mice
TREATED, DUMMY = (42, 51, 39), (30, 28, 35)


def group(c, x, values, height, colors, gap=0.36):
    """The numbers of one side, one dot for each mouse at x, and beside them their mean with one standard deviation.
    height(v) is the place on the canvas of the value v."""
    for v, colour in zip(values, colors, strict=True):
        c.point((x, height(v)), r=2.2, color=colour)
    mean, sd = statistics.fmean(values), statistics.stdev(values)
    errorbar(c, x + gap, height(mean), height(mean + sd) - height(mean))


RADIUS = 0.528             # the circle of a stop, the same in every chapter map of the volume


class Zoom:
    """A canvas that draws about the point (x, y) with every length multiplied by k: the icons of the maps are written
    for a circle of radius 0.62 and drawn in one of radius RADIUS."""

    def __init__(self, c, x, y, k):
        self.c, self.x, self.y, self.k = c, x, y, k

    def at(self, p):
        return self.x + self.k * (p[0] - self.x), self.y + self.k * (p[1] - self.y)

    def point(self, p, **kw):
        self.c.point(self.at(p), **kw)

    def segment(self, p, q, **kw):
        self.c.segment(self.at(p), self.at(q), **kw)

    def path(self, pts, **kw):
        self.c.path([self.at(p) for p in pts], **kw)

    def polygon(self, pts, **kw):
        self.c.polygon([self.at(p) for p in pts], **kw)

    def spline(self, pts, **kw):
        self.c.spline([self.at(p) for p in pts], **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self.at(p), self.k * r, **kw)

    def arc(self, p, r, a0, a1, **kw):
        self.c.arc(self.at(p), self.k * r, a0, a1, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        self.c.rounded_rect(*self.at((x0, y0)), *self.at((x1, y1)), self.k * r, **kw)


def path_map(c, stops):
    """The map of a chapter: a path with one stop for each section. A stop is (x, icon, number, lines of the title),
    and icon(c, x, y) draws inside a circle of radius 0.62 at (x, y). The canvas has one scale on both axes."""
    c.path([(0.2, 0), (9.8, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in stops:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 1.12), RADIUS, color="muted", width=0.8, fill=tint("ink", 0.95), layer=FILL)
        icon(Zoom(c, x, 1.12, RADIUS / 0.62), x, 1.12)
        c.text((x, 0.1), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.4 - 0.34 * k), "\\strut " + line, size="footnotesize")
