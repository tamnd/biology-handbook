"""Helpers shared by the figures of F5, Chapter 10, "Epidemics": the people and the boxes as the whole volume draws them,
the model run in small steps, the two data sets, and a small plot in inches."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint

CODE = "F5"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # inches from one line of words to the next
SUS, ILL, OVER = "series1", "series2", "series3"      # susceptible, infected, recovered, in the whole volume
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lines(c, x, y, words, **kw):
    """Words in lines, the first one at (x, y)."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


# --- the model --------------------------------------------------------------------------------------------------------

def sir(beta, gamma, s0, i0, days, n=1000.0, step=0.02):
    """The three equations in small steps (Runge-Kutta of order 4): rows (t, S, I, R)."""
    def rate(q):
        new = beta * q[0] * q[1] / n
        return np.array([-new, new - gamma * q[1]])
    y, rows = np.array([s0, i0], float), []
    for k in range(int(round(days / step)) + 1):
        rows.append((k * step, y[0], y[1], n - y[0] - y[1]))
        a = rate(y)
        b = rate(y + step / 2 * a)
        d = rate(y + step / 2 * b)
        e = rate(y + step * d)
        y = y + step / 6 * (a + 2 * b + 2 * d + e)
    return np.array(rows)


def school(s0=990.0, days=60):
    """The made-up school of 1,000 people: 10 ill at the start, 0.5 and 0.25 per day."""
    return sir(0.5, 0.25, s0, 10.0, days)


def final(r):
    """The solution z above 0 of z = 1 - exp(-r z), and 0 for r up to 1."""
    if r <= 1:
        return 0.0
    z = 1.0
    for _ in range(5000):
        z = 1 - math.exp(-r * z)
    return z


# --- the data ---------------------------------------------------------------------------------------------------------

def beds():
    """Boys in bed on the 14 days from 22 January 1978."""
    folder = os.path.join(ROOT, "data", "F5", "school-influenza-1978", "extract")
    with open(os.path.join(folder, "school-influenza-1978.csv"), encoding="utf-8") as f:
        return [int(row["in_bed"]) for row in csv.DictReader(f)]


def measles():
    """Rows (year, notifications) for England and Wales."""
    folder = os.path.join(ROOT, "data", "F5", "measles-england-wales", "extract")
    with open(os.path.join(folder, "measles-england-wales.csv"), encoding="utf-8") as f:
        return [(int(row["year"]), int(row["notifications"])) for row in csv.DictReader(f)]


# --- boxes, flows, influences -----------------------------------------------------------------------------------------

def box(c, x, y, name, colour, wide=0.46, high=0.36):
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.08, color=colour, width=1.0, fill=tint(colour, 0.82))
    if name:
        c.text((x, y), name)


def flow(c, p, q, width=1.2):
    c.arrow(p, q, width=width, color="ink")


def ring(c, x, y, r=0.078):
    """The sign of an influence that adds."""
    c.circle((x, y), r, color="ink", width=0.7, fill="white", n=20)
    c.segment((x - r * 0.55, y), (x + r * 0.55, y), color="ink", width=0.9)
    c.segment((x, y - r * 0.55), (x, y + r * 0.55), color="ink", width=0.9)


# --- people -----------------------------------------------------------------------------------------------------------

def head(c, x, y, r, state):
    """A face from the front: well and open, ill with a red nose, or over it and crossed."""
    colour = {"S": SUS, "I": ILL, "R": OVER}[state]
    c.circle((x, y), r, color=colour, width=1.0, fill="white" if state == "S" else tint(colour, 0.8), n=30)
    for m in (-1, 1):
        if state == "I":
            c.segment((x + m * r * 0.2, y + r * 0.22), (x + m * r * 0.52, y + r * 0.32), color="ink", width=0.9)
        else:
            c.circle((x + m * r * 0.34, y + r * 0.25), r * 0.08, color=None, fill="ink", n=10)
    if state == "I":
        c.circle((x, y - r * 0.06), r * 0.18, color=None, fill=ILL, n=14)
        c.circle((x, y - r * 0.52), r * 0.14, color="ink", width=0.7, fill="white", n=14)
        return
    t = np.radians(np.linspace(215, 325, 9))
    c.path([(x + r * 0.52 * math.cos(a), y - r * 0.02 + r * 0.52 * math.sin(a)) for a in t], color="ink", width=0.9)
    if state == "R":
        q = r * 0.86
        for m in (-1, 1):
            c.segment((x - q, y - m * q), (x + q, y + m * q), color=OVER, width=1.1)


def figurine(x, y, h):
    """The outlines of one standing person of height h, feet at (x, y): a head and a body."""
    t = np.linspace(0, 2 * math.pi, 7)[:-1]
    r = 0.14 * h
    top = [(x + r * math.cos(a), y + h - r + r * math.sin(a)) for a in t]
    body = [(-0.12, 0.0), (0.12, 0.0), (0.15, 0.36), (0.23, 0.42), (0.16, 0.69), (-0.16, 0.69), (-0.23, 0.42), (-0.15, 0.36)]
    return [np.array(top), np.array([(x + a * h, y + b * h) for a, b in body])]


# --- a small plot in inches -------------------------------------------------------------------------------------------

class Plot:
    """A plot in the box (x0, y0, x1, y1) of a drawing whose unit is the inch."""

    def __init__(self, c, xr, yr, place):
        self.c, self.xr, self.yr, self.box = c, xr, yr, place

    def __call__(self, x, y):
        (a, b), (p, q), (x0, y0, x1, y1) = self.xr, self.yr, self.box
        return (x0 + (x - a) * (x1 - x0) / (b - a), y0 + (y - p) * (y1 - y0) / (q - p))

    def axes(self, xt, yt, xword, yword="", over=0.1, xname=None, yname=None):
        """The ticks at xt and yt, the words under the plot and above it. xname and yname write the numbers."""
        c, (x0, y0, x1, y1) = self.c, self.box
        c.path([(x0, y0), (x1 + over, y0)], color="ink", width=0.8, arrow="->")
        c.path([(x0, y0), (x0, y1 + over)], color="ink", width=0.8, arrow="->")
        for v in xt:
            p = self(v, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.045), color="ink", width=0.8)
            c.text((p[0], p[1] - 0.13), (xname or str)(v))
        for v in yt:
            p = self(self.xr[0], v)
            c.segment(p, (p[0] - 0.045, p[1]), color="ink", width=0.8)
            c.text((p[0] - 0.05, p[1]), (yname or str)(v), pos="left")
        lines(c, (x0 + x1) / 2, y0 - 0.33, [xword] if isinstance(xword, str) else xword)
        if yword:
            c.text((x0 - 0.1, y1 + over + 0.12), "\\strut " + yword, pos="right")

    def line(self, xs, ys, **kw):
        self.c.path([self(x, y) for x, y in zip(xs, ys, strict=True)], **kw)

    def dot(self, x, y, colour, r=0.034, fill=None):
        self.c.circle(self(x, y), r, color=colour, width=0.9, fill=fill or colour, n=16)

    def say(self, x, y, words, pos="right", **kw):
        self.c.text(self(x, y), words if "$" in words else "\\strut " + words, pos=pos, **kw)
