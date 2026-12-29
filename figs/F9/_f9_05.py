"""Helpers shared by the figures of F9, Chapter 5, "Deep time and descent"."""

import math

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
RED = "accent"
DARK, MID, SOFT, PALE = tint("ink", 0.35), tint("ink", 0.55), tint("ink", 0.72), tint("ink", 0.88)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step, color="mutedtext", size="footnotesize", pos="center"):
    """Lines of text, one below the other, centred on (x, y) or, with pos="right", starting at x."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos=pos, size=size, color=color)


def box(c, x, y, wd, ht, lines, step, color="muted", fill="white", ink="ink", width=1.0):
    """A box centred on (x, y) with lines of text in it."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.12, color=color, fill=fill, width=width)
    words(c, x, y, lines, step, color=ink)


def frame(c, x0, x1, y0, y1, x=None, y=None, drop=0.3, lift=0.13, **kw):
    """The frame of a plot with its names in words: x below the axis, in the middle, and y above the axis."""
    ph.plot_frame(c, x0, x1, y0, y1, x=None, y=None, **kw)
    if x:
        c.text(((x0 + x1) / 2, y0 - drop * (y1 - y0)), "\\strut " + x, pos="center", size="footnotesize")
    if y:
        c.text((x0, y1 + lift * (y1 - y0)), "\\strut " + y, pos="right", size="footnotesize")


def number(c, x, y, n, r=0.36, color="accent"):
    """A stop or a step: a white number on a round spot."""
    c.circle((x, y), r, color=color, fill=color, width=0.8)
    c.text((x, y), str(n), pos="center", size="footnotesize", color="white")


class Pen:
    """Draws in the units of one object: the origin at (x, y), the scale s, and flip=-1 to face left."""

    def __init__(self, c, x, y, s, flip=1):
        self.c, self.x, self.y, self.s, self.f = c, x, y, s, flip

    def at(self, p):
        return (self.x + self.f * self.s * p[0], self.y + self.s * p[1])

    def shape(self, pts, fill="white", color="ink", width=1.0):
        self.c.spline([self.at(p) for p in pts], color=color, width=width, closed=True, fill=fill)

    def poly(self, pts, fill="white", color="ink", width=0.9):
        self.c.polygon([self.at(p) for p in pts], fill=fill, color=color, width=width)

    def line(self, p, q, color="ink", width=0.9):
        self.c.segment(self.at(p), self.at(q), color=color, width=width)

    def curve(self, pts, color="ink", width=0.9):
        self.c.spline([self.at(p) for p in pts], color=color, width=width)

    def dot(self, p, r, fill="ink", color="ink", width=0.8):
        self.c.circle(self.at(p), r * self.s, color=color, width=width, fill=fill)

    def oval(self, p, a, b, turn=0.0, fill="white", color="ink", width=0.9):
        t = math.radians(turn)
        pts = [(p[0] + a * math.cos(k) * math.cos(t) - b * math.sin(k) * math.sin(t),
                p[1] + a * math.cos(k) * math.sin(t) + b * math.sin(k) * math.cos(t))
               for k in (2 * math.pi * i / 24 for i in range(24))]
        self.shape(pts, fill=fill, color=color, width=width)


def falcon(c, x, y, s, flip=1, detail=True):
    """A young peregrine falcon that stands upright, with its feet at (x, y). It is about 2.1 s high."""
    p = Pen(c, x, y, s, flip)
    p.poly([(-0.42, 0.45), (-0.16, 0.25), (-0.34, -0.5), (-0.62, -0.46)], fill=MID)
    for fx in (0.02, 0.24):
        p.line((fx, 0.35), (fx + 0.04, 0.03), width=2.0)
        p.line((fx - 0.05, 0.03), (fx + 0.2, 0.03), width=1.6)
    p.shape([(0.05, 0.2), (0.36, 0.45), (0.5, 0.9), (0.46, 1.3), (0.4, 1.55), (0.46, 1.8), (0.36, 2.03), (0.14, 2.12),
             (-0.08, 2.03), (-0.18, 1.78), (-0.32, 1.5), (-0.48, 1.0), (-0.42, 0.5), (-0.2, 0.22)])
    if detail:
        for a, b in (((0.2, 1.3), (0.2, 1.12)), ((0.34, 1.2), (0.35, 1.0)), ((0.14, 0.98), (0.13, 0.78)),
                     ((0.28, 0.9), (0.28, 0.7)), ((0.4, 0.86), (0.39, 0.68)), ((0.08, 0.64), (0.06, 0.46)),
                     ((0.22, 0.58), (0.2, 0.42))):
            p.line(a, b, width=1.3)
    p.shape([(-0.16, 1.62), (0.02, 1.4), (0.04, 0.95), (-0.08, 0.5), (-0.28, 0.0), (-0.46, -0.28), (-0.5, 0.3),
             (-0.52, 0.9), (-0.38, 1.4)], fill=DARK)
    p.shape([(0.43, 1.9), (0.34, 2.05), (0.14, 2.12), (-0.08, 2.03), (-0.18, 1.78), (-0.02, 1.68), (0.1, 1.84),
             (0.26, 1.86)], fill="ink", width=0.6)
    p.shape([(0.18, 1.86), (0.3, 1.84), (0.27, 1.62), (0.2, 1.54), (0.17, 1.68)], fill="ink", width=0.5)
    p.poly([(0.44, 1.92), (0.56, 1.86), (0.6, 1.76), (0.57, 1.66), (0.52, 1.75), (0.45, 1.76)], fill="light")
    p.dot((0.31, 1.92), 0.045, fill="white", width=0.6)


def rabbit(c, x, y, s, fill="white", flip=1, width=0.9):
    """A rabbit that sits, from the side, facing right, with its feet on the line at y. About 2 s long."""
    p = Pen(c, x, y, s, flip)
    p.shape([(0.6, 1.2), (0.46, 1.5), (0.3, 1.84), (0.16, 1.9), (0.2, 1.6), (0.42, 1.16)], fill=fill, width=width)
    p.dot((-0.98, 0.34), 0.15, fill="white", width=width)
    p.shape([(-0.9, 0.3), (-0.8, 0.72), (-0.42, 0.98), (0.0, 0.92), (0.3, 0.86), (0.44, 1.1), (0.68, 1.24),
             (0.92, 1.08), (1.05, 0.86), (0.96, 0.72), (0.74, 0.68), (0.66, 0.44), (0.6, 0.12), (0.2, 0.04),
             (-0.5, 0.02), (-0.82, 0.08)], fill=fill, width=width)
    p.shape([(0.72, 1.22), (0.66, 1.56), (0.52, 1.92), (0.4, 1.98), (0.4, 1.66), (0.54, 1.2)], fill=fill, width=width)
    p.curve([(-0.02, 0.42), (-0.24, 0.62), (-0.56, 0.56), (-0.68, 0.24)], width=width * 0.8)
    p.shape([(-0.62, 0.0), (-0.6, 0.13), (-0.1, 0.12), (0.0, 0.0)], fill=fill, width=width)
    p.shape([(0.36, 0.0), (0.38, 0.12), (0.76, 0.12), (0.84, 0.0)], fill=fill, width=width)
    p.dot((0.78, 1.0), 0.05)


def finch_head(c, x, y, s, deep=True):
    """The head of a ground finch, facing right: `deep` gives a high beak, else a slim one."""
    p = Pen(c, x, y, s)
    p.shape([(-0.75, -0.6), (-0.6, 0.0), (-0.45, 0.4), (-0.1, 0.58), (0.25, 0.42), (0.38, 0.1), (0.3, -0.2),
             (0.2, -0.45), (0.25, -0.7), (-0.3, -0.75)], fill=MID)
    if deep:
        p.shape([(0.22, 0.42), (0.55, 0.36), (0.84, 0.06), (0.92, -0.12), (0.62, -0.2), (0.3, -0.24)], fill="white")
        p.curve([(0.34, 0.02), (0.6, -0.02), (0.9, -0.11)], width=0.7)
    else:
        p.poly([(0.33, 0.26), (0.6, 0.18), (1.02, -0.06), (0.6, -0.06), (0.35, -0.06)], fill="white")
        p.line((0.37, 0.09), (0.98, -0.04), width=0.7)
    p.dot((0.12, 0.2), 0.07, fill="white")


def smooth(pts, x):
    """The height of a broken line at x."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[0][1] if x < pts[0][0] else pts[-1][1]


GREYS = [tint("ink", k) for k in (0.62, 0.8, 0.7, 0.86, 0.58, 0.76)]
SANDS = [tint("accent", k) for k in (0.72, 0.84, 0.66, 0.8)]


def upright(c, x0, x1, y0, top, thick=0.42, lean=0.16):
    """Beds that stand almost upright between x0 and x1, from y0 up to the line `top` (points x, y)."""
    def edge(b):
        pts, y = [], y0
        while True:
            x = b + lean * (y - y0) + 0.05 * math.sin(1.7 * (y - y0))
            if y >= smooth(top, x):
                pts.append((min(max(x, x0), x1), smooth(top, x)))
                return pts
            pts.append((min(max(x, x0), x1), y))
            y += 0.06
    k, b = 0, x0 - lean * 6
    while b < x1:
        d = thick * (0.8, 1.25, 0.7, 1.1, 1.3, 0.85)[k % 6]
        left, right = edge(b), edge(b + d)
        if right[-1][0] > x0 + 0.01 and left[0][0] < x1 - 0.01:
            xa, xb = left[-1][0], right[-1][0]
            between = [q for q in top if xa < q[0] < xb]
            c.polygon([*left, *between, *reversed(right)], fill=GREYS[k % 6], color="ink", width=0.5)
        k, b = k + 1, b + d


def flat(c, x0, x1, heights, fills, base=None):
    """Flat beds between the heights; `base` (points x, y) is the uneven lower edge of the lowest bed."""
    for k, (a, b) in enumerate(zip(heights, heights[1:])):
        low = [q for q in base if x0 <= q[0] <= x1] if base and k == 0 else [(x0, a), (x1, a)]
        c.polygon([*low, (x1, b), (x0, b)], fill=fills[k % len(fills)], color="ink", width=0.5)


def stones(c, spots, r=0.12, fill=None):
    """Loose pieces of rock with corners."""
    for k, (x, y) in enumerate(spots):
        q = r * (1.0, 0.75, 1.2, 0.85)[k % 4]
        c.polygon([(x + q * a * math.cos(t + k), y + q * a * math.sin(t + k))
                   for a, t in ((1.0, 0.2), (0.8, 1.3), (1.05, 2.4), (0.85, 3.6), (1.0, 5.0))],
                  fill=fill or GREYS[k % 5], color="ink", width=0.5)
