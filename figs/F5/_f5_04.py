"""Helpers shared by the figures of F5, Chapter 4, "Limits to growth": the solution of the logistic equation, the two
data sets, a frond of duckweed, a dish with places, a flask, and axes on a sheet on which one unit is one inch of the
print."""

import csv
import math
import os
import random

from bhb.figlib import physics as ph
from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = "F5"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5")
YEAST = os.path.join(DATA, "carlson-yeast", "extract")
CENSUS = os.path.join(DATA, "us-census-1920-forecast", "extract")
PAD = 0.12                 # inches, the two margins of the canvas together
GREEN = tint("plastid", 0.45)
WET = tint("water", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the window of a canvas with aspect="equal", so that one unit is one inch."""
    c.view(0, width - PAD, 0, height - PAD)


def words(c, x, y, text, pos="center", color="ink"):
    """One line of words; the strut keeps the lines of both languages at one height."""
    c.text((x, y), "\\strut " + text, pos=pos, color=color, gap=0)


def axes(c, xr, yr, box, xticks, yticks, xname="", yname="", over=0.1, drop=0.32):
    """The axes of a graph whose data range fills the box (x0, y0, x1, y1) of the sheet. A tick is a pair (value,
    words). The name of the level axis stands under it, and that of the upright axis over its arrow."""
    f = ph.Frame(c, list(xr), list(yr), box=box)
    x0, y0, x1, y1 = box
    c.segment((x0, y0), (x1 + over, y0), width=0.6, arrow="->")
    c.segment((x0, y0), (x0, y1 + over), width=0.6, arrow="->")
    for t, text in xticks:
        p = f(t, yr[0])
        c.tick(p, (0, 1))
        c.text(p, text, pos="below", size="footnotesize", gap=2.6, tick=True)
    for t, text in yticks:
        p = f(xr[0], t)
        c.tick(p, (1, 0))
        c.text(p, text, pos="left", size="footnotesize", gap=2.6, tick=True)
    if xname:
        words(c, (x0 + x1) / 2, y0 - drop, xname)
    if yname:
        words(c, x0 - 0.1, y1 + over + 0.1, yname, pos="right")
    return lambda x, y: tuple(float(q) for q in f(x, y))


def marks(*values):
    """Ticks whose words are their numbers."""
    return [(v, f"{v:g}") for v in values]


def line(c, f, g, a, b, top=math.inf, n=160, **kw):
    """The graph of g from a to b on the axes f, cut where it goes over the top."""
    pts = [(a + (b - a) * k / n, g(a + (b - a) * k / n)) for k in range(n + 1)]
    c.path([f(x, y) for x, y in pts if y <= top], **kw)


def logistic(t, r, k, n0):
    """The solution of the logistic equation."""
    return k / (1 + (k - n0) / n0 * math.exp(-r * t))


def column(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def yeast():
    """The hours and the amounts of Carlson's culture."""
    rows = column(YEAST, "carlson-yeast.csv")
    return [int(r["hour"]) for r in rows], [float(r["amount"]) for r in rows]


def census():
    """Year, people and curve of 1920, both in millions, and whether the count went into the curve."""
    return [(int(r["year"]), int(r["people_thousand"]) / 1000, int(r["curve_thousand"]) / 1000, r["part"] == "fit")
            for r in column(CENSUS, "us-census.csv")]


def oval(x, y, a, b, turn=0.0, n=28):
    """An oval frond outline, a little narrower at one end."""
    s, q = math.sin(math.radians(turn)), math.cos(math.radians(turn))
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        u, v = a * math.cos(t), b * math.sin(t) * (1 - 0.16 * math.cos(t))
        out.append((x + q * u - s * v, y + s * u + q * v))
    return out


def dish(c, x, y, rad, fronds, places=200, seed=4, width=0.9):
    """A dish from above with its places on a spiral, and as many fronds on them as asked."""
    c.circle((x, y), rad * 1.08, color="ink", width=width, fill=WET, layer=FILL)
    taken = list(range(places))
    random.Random(seed).shuffle(taken)
    size = 0.93 * rad / math.sqrt(places)
    for i in taken[:fronds]:
        d, a = rad * 0.97 * math.sqrt((i + 0.5) / places), i * 2.399963
        c.polygon(oval(x + d * math.cos(a), y + d * math.sin(a), 0.9 * size, 0.76 * size, math.degrees(a) + 40 * i, 14),
                  fill=GREEN, color="plastid", width=0.3)


def rule(c, x, y, wide, high, names):
    """The equation as a box with one flow and two influences. names: the flow, the box, the upper and the lower
    path, and the circle."""
    flow, box, more, circle = names
    bx = x + 0.66 * wide
    turn = x + 0.36 * wide
    c.rounded_rect(bx, y - 0.27, x + wide, y + 0.27, 0.09, color="ink", width=1.1, fill="white")
    for k, text in enumerate(box):
        words(c, (bx + x + wide) / 2, y + (0.09 - 0.18 * k if len(box) > 1 else 0), text)
    c.segment((x, y), (bx, y), width=1.3, arrow="->")
    words(c, x, y + 0.14, flow, pos="right")
    mid = (bx + x + wide) / 2
    c.path([(mid, y + 0.27), (mid, y + high), (turn, y + high), (turn, y + 0.05)], color="accent", width=0.9,
           dash="dashed", arrow="->")
    c.text((turn + 0.12, y + 0.2), "$+$", color="accent")
    words(c, (turn + mid) / 2, y + high + 0.13, more)
    r = 0.09
    c.path([(mid, y - 0.27), (mid, y - high), (turn + r + 0.02, y - high)], color="accent", width=0.9, dash="dashed",
           arrow="->")
    c.text((turn + r + 0.16, y - high + 0.12), "$-$", color="accent")
    c.circle((turn, y - high), r, color="ink", width=1.0, fill="white")
    c.segment((turn, y - high + r), (turn, y - 0.05), color="accent", width=0.9, dash="dashed", arrow="->")
    c.text((turn + 0.12, y - 0.18), "$+$", color="accent")
    words(c, turn - r - 0.06, y - high, circle, pos="left")


RADIUS = 0.3               # the circle of a stop, in inches
FIT = 0.33                 # an icon draws in a circle of this radius


class Zoom:
    """A canvas on which an icon draws about (0, 0): lengths are multiplied by k and moved to (x, y)."""

    def __init__(self, c, x, y, k):
        self.c, self.x, self.y, self.k = c, x, y, k

    def at(self, p):
        return self.x + self.k * float(p[0]), self.y + self.k * float(p[1])

    def dot(self, p, **kw):
        self.c.point(self.at(p), **kw)

    def path(self, pts, **kw):
        self.c.path([self.at(p) for p in pts], **kw)

    def polygon(self, pts, **kw):
        self.c.polygon([self.at(p) for p in pts], **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self.at(p), self.k * r, **kw)


def path_map(c, stops, wide, row=1.3):
    """The stops of the chapter in two rows: an icon over a dot with its number, and the title under it."""
    n = (len(stops) + 1) // 2
    for r in range(2):
        y, part = -row * r, stops[:n] if r == 0 else stops[n:]
        c.path([(0, y), (wide, y)], color="muted", width=1.2, arrow="->")
        for k, (icon, title) in enumerate(part):
            x = (wide - 0.1) * (k + 0.5) / len(part)
            c.point((x, y), color="ink", r=2.2)
            c.circle((x, y + 0.53), RADIUS, color="muted", width=0.8, fill=tint("ink", 0.95), layer=FILL)
            icon(Zoom(c, x, y + 0.53, RADIUS / FIT))
            c.text((x + 0.06, y + 0.02), str(r * n + k + 1), pos="above right", size="footnotesize", color="mutedtext",
                   gap=1.0)
            for i, text in enumerate(title):
                words(c, x, y - 0.16 - 0.17 * i, text)
