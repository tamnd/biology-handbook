"""Helpers shared by the figures of M1, Chapter 8, "Holding on". One unit of a drawing is one inch on the page.

In the whole chapter a protein is a round shape in plum with a notch, and its ligand is a dot in the accent colour."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint

CODE = "M1"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M1")
SETS = ("fad-binding", "oxymyoglobin")      # the data sets of this chapter: a new set of another chapter leaves these pictures current
BODY = tint("protein", 0.62)
HAZE = tint("muted", 0.86)
BLOOD = tint("energy", 0.86)


def inch(c, w=None, h=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    if w:
        c.view(0, w, 0, h)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def rows(name):
    with open(os.path.join(DATA, name, "extract", name + ".csv"), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def one_pocket(x, half):
    """The share of full pockets at the free ligand x."""
    return x / (x + half)


def pair(p, q, k):
    """The complex in a closed tube with the totals p and q (the exact equation of Section 6)."""
    s = p + q + k
    return (s - math.sqrt(s * s - 4 * p * q)) / 2


# ------------------------------------------------------------------------------------------------ proteins
def protein(c, x, y, r, full=False, way=90.0, body=BODY, width=0.9):
    """A protein of radius r at (x, y) with a notch towards `way` degrees, and its ligand when it is full."""
    bite, d = 0.46 * r, 0.92 * r
    a = math.degrees(math.acos((d * d + r * r - bite * bite) / (2 * d * r)))
    out = [(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))) for t in np.linspace(way + a, way + 360 - a, 60)]
    qx, qy = x + d * math.cos(math.radians(way)), y + d * math.sin(math.radians(way))
    first = math.degrees(math.atan2(out[-1][1] - qy, out[-1][0] - qx))
    last = math.degrees(math.atan2(out[0][1] - qy, out[0][0] - qx))
    while last > first:
        last -= 360
    inner = [(qx + bite * math.cos(math.radians(t)), qy + bite * math.sin(math.radians(t))) for t in np.linspace(first, last, 24)]
    c.path(out + inner[1:-1], closed=True, fill=body, color="protein", width=width)
    if full:
        ligand(c, qx, qy, 0.36 * r)
    return qx, qy


def ligand(c, x, y, r=0.05):
    c.circle((x, y), r, fill="accent", color="accent", width=0.4)


# ------------------------------------------------------------------------------------------------ graphs
class Plot:
    """Axes in a box of the page, in inches. An axis with log=True has steps of ten."""

    def __init__(self, c, box, xr, yr, log=False):
        self.c, self.box, self.xr, self.yr, self.log = c, box, xr, yr, log

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        a, b = self.xr
        t = (math.log10(x) - math.log10(a)) / (math.log10(b) - math.log10(a)) if self.log else (x - a) / (b - a)
        s = (y - self.yr[0]) / (self.yr[1] - self.yr[0])
        return x0 + t * (x1 - x0), y0 + s * (y1 - y0)

    def axes(self, xticks, yticks, xlabel, ylabel, xnames=None, ynames=None, drop=0.40):
        c, (x0, y0, x1, y1) = self.c, self.box
        c.arrow((x0, y0), (x1 + 0.10, y0), width=0.8)
        c.arrow((x0, y0), (x0, y1 + 0.12), width=0.8)
        for k, t in enumerate(xticks):
            x = self(t, self.yr[0])[0]
            c.segment((x, y0), (x, y0 - 0.04), width=0.7)
            c.label((x, y0 - 0.05), xnames[k] if xnames else f"{t:g}", pos="below", tick=True)
        for k, t in enumerate(yticks):
            y = self(self.xr[0], t)[1]
            c.segment((x0, y), (x0 - 0.04, y), width=0.7)
            c.label((x0 - 0.05, y), ynames[k] if ynames else f"{t:g}", pos="left", tick=True)
        say(c, (x0 + x1) / 2, y0 - drop, xlabel)
        if ylabel:
            say(c, x0 - 0.30, y1 + 0.27, ylabel, pos="right", gap=0)

    def curve(self, f, a, b, n=160, **kw):
        if self.log:
            xs = np.logspace(math.log10(a), math.log10(b), n)
        else:
            xs = a + (b - a) * np.linspace(0, 1, n) ** 1.6
        kw.setdefault("color", "protein")
        kw.setdefault("width", 1.7)
        self.c.path([self(x, f(x)) for x in xs], **kw)

    def dot(self, x, y, r=2.4, color="ink", **kw):
        self.c.point(self(x, y), color=color, r=r, **kw)

    def guide(self, *pts, color="mutedtext"):
        self.c.path([self(*p) for p in pts], color=color, width=0.7, dash="dashed")
