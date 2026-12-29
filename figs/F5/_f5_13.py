"""Helpers shared by the figures of F5, Chapter 13, "Space": the open map of the muskrat, the rule of the row of boxes,
the front, and the signs of the volume (boxes, flows, pushes, a small plot in inches)."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint

CODE = "F5"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # inches from one line of words to the next
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5", "muskrat-map", "extract")

HERE = "series1"                              # a density on a map
ACTIVATOR, INHIBITOR = "series2", "series1"   # the two substances, in the whole chapter


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lines(c, x, y, words, **kw):
    """Words in lines, the first one at (x, y)."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


# --- the open map -----------------------------------------------------------------------------------------------------

def outlines():
    """The outline of each year as an array of (east, north) in km from the middle of the range of 1905."""
    out = {}
    with open(os.path.join(DATA, "outlines.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            out.setdefault(int(row["year"]), []).append((float(row["east_km"]), float(row["north_km"])))
    return {year: np.array(p) for year, p in out.items()}


def radii():
    """Rows (year, radius in km, whether the whole border is on the map)."""
    with open(os.path.join(DATA, "areas.csv"), encoding="utf-8") as f:
        return [(int(r["year"]), float(r["radius_km"]), r["complete"] == "yes") for r in csv.DictReader(f)]


# --- the signs of the volume ------------------------------------------------------------------------------------------

def box(c, x, y, name, colour="ink", wide=0.44, high=0.34, light=0.82, width=1.0):
    """A state variable: a box with round corners, its centre at (x, y)."""
    fill = "white" if colour == "ink" else tint(colour, light)
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.08, color=colour, width=width, fill=fill)
    if name:
        c.text((x, y), name if "$" in name else "\\strut " + name)


def push(c, *pts, sign="+", at=None, color="ink"):
    """An influence: a dashed arrow with its sign in a small ring."""
    if len(pts) == 2:
        c.arrow(pts[0], pts[1], width=0.8, dash="dashed", color=color)
    else:
        c.spline(pts, width=0.8, dash="dashed", color=color, arrow="->")
    if at is not None:
        ring(c, at[0], at[1], sign, color=color)


def ring(c, x, y, sign="+", r=0.075, color="ink"):
    c.circle((x, y), r, color=color, width=0.7, fill="white", n=20)
    c.segment((x - r * 0.55, y), (x + r * 0.55, y), color=color, width=0.9)
    if sign == "+":
        c.segment((x, y - r * 0.55), (x, y + r * 0.55), color=color, width=0.9)


def both_ways(c, x, y, half, width=1.0, color="ink"):
    """A double arrow of the half length `half` around (x, y): how far something spreads."""
    c.arrow((x, y), (x + half, y), width=width, color=color)
    c.arrow((x, y), (x - half, y), width=width, color=color)


# --- animals ----------------------------------------------------------------------------------------------------------

def half_height(q):
    """The half height of the body of an angelfish at the share q of its length, snout at 0."""
    q = np.asarray(q, dtype=float)
    return np.where(q < 0.42, 0.335 * np.sqrt(np.clip(1 - ((0.42 - q) / 0.42) ** 2, 0, 1)) ** 1.25,
                    0.055 + 0.28 * np.cos(np.clip((q - 0.42) / 0.46, 0, 1) * np.pi / 2) ** 0.8)


def angelfish(c, x, y, size, wide, narrow=(), thick=0.045, thin=0.02):
    """A young angelfish, head to the left, its middle at (x, y): dark blue with pale stripes at the shares `wide` and
    `narrow` of its length."""
    at = lambda q, h: (x + (q - 0.5) * size, y + h * size)      # noqa: E731
    skin, pale = "dna", "white"
    q = np.linspace(0, 0.88, 50)
    h = half_height(q)
    c.polygon([at(0.85, 0.05), at(1.0, 0.14), at(0.975, 0.0), at(1.0, -0.14), at(0.85, -0.05)], fill=tint(skin, 0.25), color="ink", width=0.6)
    c.path([at(a, b) for a, b in zip(q, h, strict=True)] + [at(a, -b) for a, b in zip(q[::-1], h[::-1], strict=True)], closed=True,
           fill=skin, color="ink", width=0.8)
    t = np.linspace(-1, 1, 25)
    for places, half in ((wide, thick / 2), (narrow, thin / 2)):
        for s in places:
            mid = s + 0.05 * t ** 2
            top = [at(m - half, k * 0.97 * half_height(m - half)) for m, k in zip(mid, t, strict=True)]
            end = [at(m + half, k * 0.97 * half_height(m + half)) for m, k in zip(mid, t, strict=True)]
            c.path(top + end[::-1], closed=True, fill=pale, color=None)
    c.circle(at(0.13, 0.055), 0.022 * size, color="ink", width=0.5, fill="white", n=16)
    c.circle(at(0.13, 0.055), 0.010 * size, color=None, fill="ink", n=10)
    c.path([at(0.005, -0.015), at(0.045, -0.03)], color="white", width=0.7)


# --- the rules of the chapter -----------------------------------------------------------------------------------------

def mixed(n, steps, start=16.0, share=0.25):
    """A row of 2n + 1 boxes, all in the middle at the start, after `steps` steps of mixing."""
    row = np.zeros(2 * n + 1)
    row[n] = start
    for _ in range(steps):
        row = row * (1 - 2 * share) + share * np.concatenate([[0], row[:-1]]) + share * np.concatenate([row[1:], [0]])
    return row


def front(years, r=1.1, d=27.5, full=5.0, length=360.0, dx=0.5, dt=0.002):
    """The density (as a share of the limit) along a line for each of the whole `years`: x and one row for each year."""
    x = np.arange(0, length, dx) + dx / 2
    n = (x < full).astype(float)
    rows, k = [], d * dt / dx ** 2
    for year in range(1, max(years) + 1):
        for _ in range(round(1 / dt)):
            left, right = np.concatenate([[n[0]], n[:-1]]), np.concatenate([n[1:], [n[-1]]])
            n = n + k * (left - 2 * n + right) + dt * r * n * (1 - n)
        if year in years:
            rows.append(n.copy())
    return x, rows


def skin(ratio, more=0.0, cells=60, hours=150, dt=0.01, seed=3):
    """The activator on a skin of cells by cells (joined at the edges), with the rules of the chapter: D_u = 1, D_w =
    `ratio`, the term -u^3 that stops the growth, and `more` times u^2."""
    g = np.random.default_rng(seed)
    u, v = 0.02 * (g.random((cells, cells)) - 0.5), np.zeros((cells, cells))

    def bend(a):
        return np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1) - 4 * a

    for _ in range(round(hours / dt)):
        u, v = u + dt * (bend(u) + u - 2 * v + more * u * u - u ** 3), v + dt * (ratio * bend(v) + 2 * u - 3 * v)
    return u


# --- a small plot in inches -------------------------------------------------------------------------------------------

class Plot:
    """A plot in the box (x0, y0, x1, y1) of a drawing whose unit is the inch."""

    def __init__(self, c, xr, yr, place):
        self.c, self.xr, self.yr, self.box = c, xr, yr, place

    def __call__(self, x, y):
        (a, b), (p, q), (x0, y0, x1, y1) = self.xr, self.yr, self.box
        return (x0 + (x - a) * (x1 - x0) / (b - a), y0 + (y - p) * (y1 - y0) / (q - p))

    def axes(self, xt, yt, xword, yword, over=0.12):
        c, (x0, y0, x1, y1) = self.c, self.box
        c.path([(x0, y0), (x1 + over, y0)], color="ink", width=0.8, arrow="->")
        c.path([(x0, y0), (x0, y1 + over)], color="ink", width=0.8, arrow="->")
        for v in xt:
            p = self(v, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.045), color="ink", width=0.8)
            c.text((p[0], p[1] - 0.13), f"{v}")
        for v in yt:
            p = self(self.xr[0], v)
            c.segment(p, (p[0] - 0.045, p[1]), color="ink", width=0.8)
            c.text((p[0] - 0.05, p[1]), f"{v}", pos="left")
        c.text(((x0 + x1) / 2, y0 - 0.32), xword)
        c.text((x0 - 0.1, y1 + over + 0.12), yword, pos="right")

    def line(self, xs, ys, **kw):
        self.c.path([self(x, y) for x, y in zip(xs, ys, strict=True)], **kw)


def small_wave(x):
    """A front as a shape for small drawings: 1 far on the left, 0 far on the right, one half at 0."""
    return 1 / (1 + math.e ** x)
