"""Helpers shared by the figures of F5, Chapter 16, "A model that others can run": boxes, flows and pushes as the whole
volume draws them, the sunflowers of 1919 with their curve, and a small plot in inches."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint

CODE = "F5"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # inches from one line of words to the next
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5", "sunflower-1919", "extract", "heights.csv")


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lines(c, x, y, words, **kw):
    """Words in lines, the first one at (x, y)."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


# --- the signs of the volume ------------------------------------------------------------------------------------------

def box(c, x, y, name, colour="ink", wide=0.44, high=0.34, light=0.82, width=1.0):
    """A state variable: a box with round corners, its centre at (x, y)."""
    fill = "white" if colour == "ink" else tint(colour, light)
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.08, color=colour, width=width, fill=fill)
    if name:
        c.text((x, y), name if "$" in name else "\\strut " + name)


def flow(c, *pts, width=1.2, color="ink"):
    """A flow: a solid arrow along which something moves."""
    if len(pts) == 2:
        c.arrow(pts[0], pts[1], width=width, color=color)
    else:
        c.spline(pts, width=width, color=color, arrow="->")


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


# --- things -----------------------------------------------------------------------------------------------------------

def leaf(c, x, y, long, angle, width=0.6):
    """A leaf on a short stalk that starts at (x, y) and points along `angle` in degrees."""
    a = math.radians(angle)
    half = [(0.22, 0), (0.32, 0.2), (0.5, 0.25), (0.78, 0.12), (1.0, 0)]
    q = np.array(half + [(u, -v) for u, v in half[-2:0:-1]]) * long
    turn = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    pts = q @ turn + (x, y)
    tip = np.array([(0.85 * long, 0)]) @ turn + (x, y)
    c.spline(pts, closed=True, color="ink", width=width, fill=tint("plastid", 0.45))
    c.segment((x, y), tuple(tip[0]), color="ink", width=width * 0.8)


def flower(c, x, y, r, width=0.6, rays=16):
    """The head of a sunflower from the front."""
    for k in range(rays):
        a = 2 * math.pi * k / rays
        u, v = np.array((math.cos(a), math.sin(a))), np.array((-math.sin(a), math.cos(a)))
        o = np.array((x, y))
        c.polygon([tuple(o + r * p) for p in (0.5 * u - 0.11 * v, 0.8 * u - 0.15 * v, 1.0 * u, 0.8 * u + 0.15 * v, 0.5 * u + 0.11 * v)], color="ink",
                  width=width * 0.7, fill=tint("rna", 0.45))
    c.circle((x, y), 0.56 * r, color="ink", width=width, fill=tint("membrane", 0.35), n=30)


def sunflower(c, x, y, high, head=0.0, most=0.24, width=0.7):
    """A sunflower whose stem goes from (x, y) up by `high`, with leaves in pairs of growing size and perhaps a head."""
    pairs = max(1, min(7, round(high / 0.3)))
    c.segment((x, y), (x, y + high), color="plastid", width=1.0 + min(1.4, high * 0.6))
    for k in range(pairs):
        share = (k + 0.6) / pairs
        long = min(most, 0.1 + 0.12 * high) * (0.62 + 0.55 * math.sin(math.pi * (0.18 + 0.72 * share)))
        for m in (-1, 1):
            tilt = 20 + 25 * share
            leaf(c, x, y + high * share * 0.93, long, tilt if m > 0 else 180 - tilt, width=width)
    if head:
        flower(c, x, y + high, head, width=width)
    else:
        for tilt in (65, 90, 115):
            leaf(c, x, y + high - 0.09, 0.09, tilt, width=width * 0.8)


# --- the curves -------------------------------------------------------------------------------------------------------

RATE, TOP, FIRST = 0.0969, 254.5, 8.92          # version 1.0
SLOPE, HALF = 0.0421, 34.2                      # the constants that the paper prints


def heights():
    """The twelve days and the twelve mean heights of the paper."""
    with open(DATA, newline="") as h:
        rows = list(csv.DictReader(h))
    return [float(r["day"]) for r in rows], [float(r["mean_height_cm"]) for r in rows]


def logistic(t, top=TOP, rate=RATE, half=None, first=FIRST):
    """The closed formula, from the day of the half height or from the start."""
    t = np.asarray(t, dtype=float)
    if half is None:
        return top / (1 + (top / first - 1) * np.exp(-rate * t))
    return top / (1 + np.exp(-rate * (t - half)))


def straight(step, days, top=TOP, rate=RATE, first=FIRST):
    """Straight steps: the days and the heights."""
    ts, hs = [0.0], [first]
    while ts[-1] < days - 1e-9:
        hs.append(hs[-1] + step * rate * hs[-1] * (1 - hs[-1] / top))
        ts.append(ts[-1] + step)
    return ts, hs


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
