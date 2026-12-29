"""Helpers of the figures of M2, Chapter 4. One unit of a canvas is one inch on paper (call inch(c) first).

A carbon is a disc with the number that it had in glucose: 1 to 3 blue (series1), 4 to 6 orange (series2). A pill is the
place of two numbers, one for each half: 3|4, 2|5, 1|6. A phosphate is a small disc with P in the colour of energy, an
enzyme is plum. The coins and the squares come from _m2_map."""

import math

import numpy as np
from _m2_map import coin, inch, metabolic_map, square
from bhb.figlib import BACK, FILL, MAIN, MARK, Canvas, tint

__all__ = ["BACK", "FILL", "MAIN", "MARK", "Part", "bond", "carbon", "card", "chain", "coin", "down", "enzyme", "frame", "inch",
           "lines", "metabolic_map", "oxygen", "phos", "pill", "pills", "square", "swap", "tint"]

ENZ, P_DISC = "protein", "energy"
LOW, HIGH = "series1", "series2"
R = 0.08


class Part(Canvas):
    """A part of a canvas with its own origin (and scale s): the point p of the part lies at `at` + s p."""

    def __init__(self, c, at=(0.0, 0.0), s=1.0):
        super().__init__()
        self.base, self.at, self.s, self.items = c, np.asarray(at, float), s, c.items

    def P(self, p):
        return self.base.P(self.at + np.asarray(p, float) * self.s)

    def circle(self, c, r, **kw):
        return self.base.circle(self.at + self.s * np.asarray(c, float), r * self.s, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        (x, y), s = self.at, self.s
        return self.base.rounded_rect(x + s * x0, y + s * y0, x + s * x1, y + s * y1, r * s, **kw)


def hue(n):
    return LOW if n <= 3 else HIGH


def carbon(c, p, n, r=R):
    """A carbon as a disc with its number in glucose."""
    c.circle(p, r, fill=tint(hue(n), 0.62), color="ink", width=0.7, layer=MARK)
    c.label(p, str(n), pos="center")


def pill(c, p, a, b, r=R):
    """One place in two molecules: carbon a of the one half and carbon b of the other."""
    (x, y), w = p, 1.62 * r
    t = np.linspace(math.pi / 2, 3 * math.pi / 2, 24)
    left = [(x - w + r + r * math.cos(k), y + r * math.sin(k)) for k in t]
    right = [(2 * x - px, py) for px, py in left]
    c.path([(x, y + r), *left, (x, y - r)], closed=True, fill=tint(hue(a), 0.62), color=tint(hue(a), 0.62), width=0.1,
           layer=MARK)
    c.path([(x, y + r), *right, (x, y - r)], closed=True, fill=tint(hue(b), 0.62), color=tint(hue(b), 0.62), width=0.1,
           layer=MARK)
    c.path([*left, *reversed(right)], closed=True, color="ink", width=0.7, layer=MARK)
    c.path([(x, y - r), (x, y + r)], color="ink", width=0.4, layer=MARK)
    c.label((x - 0.52 * w, y), str(a), pos="center")
    c.label((x + 0.52 * w, y), str(b), pos="center")


def phos(c, p, r=0.07):
    """A phosphate group."""
    c.circle(p, r, fill=tint(P_DISC, 0.45), color="ink", width=0.7, layer=MARK)
    c.label(p, r"\mathrm{P}", pos="center")


def bond(c, p, q, double=False, color="ink", width=1.0, gap=0.022, **kw):
    """A bond, or two lines side by side."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]]) * gap
    for s in (1, -1) if double else (0,):
        c.path([p + s * n, q + s * n], color=color, width=width, layer=FILL, **kw)


def oxygen(c, p, q, r=R, double=True):
    """The oxygen q of the carbon p: the bond (two lines for C=O) and the letter."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.hypot(*(q - p))
    bond(c, p + 0.6 * r * u, q - 0.062 * u, double)
    c.label(q, r"\mathrm{O}", pos="center")


def chain(c, at, numbers, step=0.158, along=(1, 0), r=R, skip=()):
    """Carbons in a row from `at`; gives their places. `skip`: the pairs that have no bond between them."""
    d = np.asarray(along, float) * step
    places = {n: np.asarray(at, float) + k * d for k, n in enumerate(numbers)}
    for a, b in zip(numbers, numbers[1:]):
        if (a, b) not in skip:
            bond(c, places[a], places[b])
    for n, p in places.items():
        carbon(c, p, n, r)
    return places


def pills(c, at, step=0.295, along=(1, 0), r=R, double=False):
    """The chain 3|4, 2|5, 1|6 from `at`; double=True: a double bond between the last two. Gives the three places."""
    d = np.asarray(along, float) * step
    ps = [np.asarray(at, float) + k * d for k in range(3)]
    bond(c, ps[0], ps[1])
    bond(c, ps[1], ps[2], double, gap=0.03 if double else 0)
    for p, (a, b) in zip(ps, ((3, 4), (2, 5), (1, 6)), strict=True):
        pill(c, p, a, b, r)
    return ps


def down(c, x, y0, y1, full=True, width=1.3):
    """The arrow of a step from y0 down to y1: one head for a step far from equilibrium, two arrows for one near it."""
    if full:
        c.arrow((x, y0), (x, y1), color="ink", width=width)
    else:
        c.arrow((x - 0.03, y0), (x - 0.03, y1), color="ink", width=0.8)
        c.arrow((x + 0.03, y1), (x + 0.03, y0), color="ink", width=0.8)


def swap(c, x, y0, y1, first, last, out=0.2, side=1):
    """What goes in and what comes out beside the arrow at x: first(c, p) at the top, last(c, p) at the bottom."""
    m, h = (y0 + y1) / 2, abs(y0 - y1) / 2
    a, b = np.array([x + side * out, m + 0.62 * h]), np.array([x + side * out, m - 0.62 * h])
    c.spline([(a[0] - side * 0.09, a[1]), (x + side * 0.045, m), (b[0] - side * 0.09, b[1])], color="muted", width=0.8,
             arrow="->")
    first(c, a)
    last(c, b)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines: "the rate|law". The key in the map has two backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def frame(c, x0, y0, x1, y1):
    """Hold the size of a panel: two points that do not show, so that the panels of a figure stand on one line."""
    for p in ((x0, y0), (x1, y1)):
        c.path([p, (p[0] + 0.001, p[1])], color="white", width=0.1, layer=BACK)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.7, r=0.06, **kw):
    """A box with round corners."""
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or tint("ink", 0.965), color=color, width=width, **{"layer": BACK, **kw})


def enzyme(c, at, w=1.0, h=0.5, k=0.72):
    """An enzyme as a plain plum shape with a flat, hollow top."""
    x, y = at
    pts = [(-0.5, 0.1), (-0.42, 0.44), (-0.2, 0.42), (0.0, 0.3), (0.2, 0.42), (0.42, 0.44), (0.5, 0.1), (0.38, -0.4),
           (0.0, -0.5), (-0.38, -0.4)]
    c.spline([(x + w * a, y + h * b) for a, b in pts], closed=True, color=ENZ, width=0.9, fill=tint(ENZ, k), layer=BACK)
