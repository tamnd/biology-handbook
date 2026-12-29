"""Helpers of the figures of F7, Chapter 8, "Light". One unit of a drawing is one inch on the page.

The colour of a cup is computed: red light falls to 10^-A, green light to 10^-0.42A and blue light hardly falls."""

import os
import csv
import math
from pathlib import Path

import numpy as np
from bhb.figlib import BACK, tint  # noqa: F401

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
RED, GREEN, BLUE, VIOLET = "#C8372D", "#1E8A4C", "#2563C4", "#6D3FB5"
GLASS, PAPER, LAMP = "#5B6472", "#F7F3EA", "#F4C542"
PALE = tint("muted", 0.86)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def water(a):
    """The colour of blue water that takes red light with the absorbance a."""
    share = (0.97 * 10 ** (-a), 0.97 * 10 ** (-0.42 * a), 0.99 * 10 ** (-0.07 * a))
    return "#" + "".join(f"{round(255 * v):02X}" for v in share)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law"."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def cup(c, x, y, a, wide=0.7, high=0.75, full=0.8, width=1.0):
    """A glass cup from the side, with its foot at (x, y); it narrows a little downward."""
    low = 0.86

    def edge(t):
        return wide / 2 * (low + (1 - low) * t)

    top = high * full
    c.polygon([(x - edge(0), y), (x + edge(0), y), (x + edge(full), y + top), (x - edge(full), y + top)], fill=water(a), color=water(a), width=0.2)
    c.polyline([(x - edge(1), y + high), (x - edge(0), y), (x + edge(0), y), (x + edge(1), y + high)], color=GLASS, width=width)


def cuvette(c, x, y, a, wide=0.36, high=0.62, width=1.0):
    """A square cup of the laboratory, with its foot at (x, y)."""
    c.rounded_rect(x - wide / 2, y, x + wide / 2, y + 0.8 * high, 0.01, fill=water(a), color=water(a), width=0.2)
    c.polyline([(x - wide / 2, y + high), (x - wide / 2, y), (x + wide / 2, y), (x + wide / 2, y + high)], color=GLASS, width=width)


def wave(c, x0, x1, y, length, color, amp=0.05, width=1.2, tip=True):
    """A packet of light that runs from x0 to x1."""
    sign = 1 if x1 > x0 else -1
    far = abs(x1 - x0) - (0.09 if tip else 0)
    t = np.linspace(0, far, max(24, int(far / length * 14)))
    c.polyline(np.stack([x0 + sign * t, y + amp * np.sin(2 * math.pi * t / length)], axis=1), color=color, width=width)
    if tip:
        end = x0 + sign * far
        c.arrow((end, y), (end + sign * 0.11, y), color=color, width=width)


class Chart:
    """Axes in inches: a rectangle wide x high with its lower left corner at `at`."""

    def __init__(self, c, at, wide, high, xr, yr):
        self.c, self.at, self.wide, self.high, self.xr, self.yr = c, at, wide, high, xr, yr

    def __call__(self, x, y):
        (a, b), (u, v) = self.xr, self.yr
        return self.at[0] + self.wide * (x - a) / (b - a), self.at[1] + self.high * (y - u) / (v - u)

    def axes(self, xs, ys, xname="", yname="", form="g", yform=None):
        c, (x0, y0) = self.c, self.at
        c.arrow((x0, y0), (x0 + self.wide + 0.14, y0), width=0.7)
        c.arrow((x0, y0), (x0, y0 + self.high + 0.14), width=0.7)
        for x in xs:
            c.tick(self(x, self.yr[0]), (0, 1))
            c.label(self(x, self.yr[0]), f"{x:{form}}", pos="below", gap=3, size="footnotesize", tick=True)
        for y in ys:
            c.tick(self(self.xr[0], y), (1, 0))
            c.label(self(self.xr[0], y), f"{y:{yform or form}}", pos="left", gap=3, size="footnotesize", tick=True)
        if xname:
            c.text((x0 + self.wide / 2, y0 - 0.2), xname, pos="below")
        if yname:
            c.text((x0 + 0.05, y0 + self.high + 0.1), yname, pos="right")

    def curve(self, xs, ys, **kw):
        self.c.curve([self(x, y) for x, y in zip(xs, ys, strict=True)], **kw)


# ------------------------------------------------------------------------------- the barrel of 1EMA
AXIS = np.array([-0.18328, 0.79397, -0.57968])
SIDE = np.array([0.0, -0.58967, -0.80765])
FRONT = np.array([-0.98306, -0.14802, 0.10807])
MIDDLE = np.array([2.5077, 2.867, 3.7957])
# the bonds of the light-making group, by the names of the atoms
BONDS = [("N1", "CA1"), ("CA1", "CB1"), ("CB1", "CG1"), ("CB1", "OG1"), ("CA1", "C1"), ("C1", "N2"), ("C1", "N3"), ("N3", "C2"),
         ("C2", "O2"), ("C2", "CA2"), ("CA2", "N2"), ("N3", "CA3"), ("CA3", "C3"), ("C3", "O3"), ("CA2", "CB2"), ("CB2", "CG2"),
         ("CG2", "CD1"), ("CG2", "CD2"), ("CD1", "CE1"), ("CD2", "CE2"), ("CE1", "CZ"), ("CE2", "CZ"), ("CZ", "OH")]


def barrel(turn=0.0):
    """The atoms of 1EMA with the axis of the barrel upright. Each is (part, number, strand, atom, x, height, depth) in nm;
    depth grows toward the viewer. `turn` rotates the barrel about its axis, in degrees."""
    path = Path(__file__).resolve().parents[2] / "data" / "F7" / "gfp-1ema" / "extract" / "gfp-1ema.csv"
    ct, st = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    out = []
    with path.open() as f:
        for r in csv.DictReader(f):
            p = np.array([float(r[k]) for k in ("x_nm", "y_nm", "z_nm")]) - MIDDLE
            u, h, w = p @ SIDE, p @ AXIS, p @ FRONT
            out.append((r["part"], int(r["number"]), r["strand"], r["atom"], ct * u + st * w, h, -st * u + ct * w))
    return out


def smooth(pts, n=6):
    """A soft line through the points (Catmull and Rom)."""
    p = np.asarray(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:], strict=False):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.array([*out, p[-2]])
