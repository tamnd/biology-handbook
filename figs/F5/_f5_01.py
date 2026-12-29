"""Helpers shared by the figures of F5, Chapter 1, "What a model is for": boxes, flows and pushes as the whole volume
draws them, the people of the ship, the ship itself run by the rule of the chapter, and a small plot in inches."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "F5"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # inches from one line of words to the next

NOT_YET, ILL, OVER = "series1", "series2", "series3"      # susceptible, infected, recovered, in the whole volume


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


# --- people -----------------------------------------------------------------------------------------------------------

def dot(c, x, y, state, r=0.048):
    """One person as a sign: open for not yet ill, filled for ill, crossed for recovered."""
    if state == "S":
        c.circle((x, y), r, color=NOT_YET, width=0.9, fill="white", n=16)
    elif state == "I":
        c.circle((x, y), r, color=ILL, width=0.9, fill=ILL, n=16)
    else:
        c.circle((x, y), r, color=OVER, width=0.9, fill="white", n=16)
        q = r * 0.62
        c.segment((x - q, y - q), (x + q, y + q), color=OVER, width=0.9)
        c.segment((x - q, y + q), (x + q, y - q), color=OVER, width=0.9)


def face(c, x, y, r, state):
    """A face: with a smile, with a red nose and a cough, or with a smile and a tick beside it."""
    c.circle((x, y), r, color="ink", width=0.9, fill=tint({"S": NOT_YET, "I": ILL, "R": OVER}[state], 0.82), n=30)
    for m in (-1, 1):
        if state == "I":
            c.segment((x + m * r * 0.2, y + r * 0.22), (x + m * r * 0.52, y + r * 0.3), color="ink", width=0.9)
        else:
            c.circle((x + m * r * 0.34, y + r * 0.25), r * 0.07, color=None, fill="ink", n=10)
    if state == "I":
        c.circle((x, y - r * 0.05), r * 0.17, color=None, fill=ILL, n=14)
        c.circle((x, y - r * 0.5), r * 0.14, color="ink", width=0.7, fill="white", n=14)
    else:
        t = np.radians(np.linspace(215, 325, 9))
        c.path([(x + r * 0.52 * math.cos(a), y - r * 0.02 + r * 0.52 * math.sin(a)) for a in t], color="ink", width=0.9)
    if state == "R":
        c.path([(x + r * 0.95, y + r * 0.7), (x + r * 1.15, y + r * 0.45), (x + r * 1.55, y + r * 1.15)], color=OVER, width=1.6)


# --- the ship ---------------------------------------------------------------------------------------------------------

BETA, GAMMA = 0.8, 0.4
START = (95.0, 5.0, 0.0)


def ship(days, omega=0.0, start=START, beta=BETA, gamma=GAMMA):
    """The rule of the chapter with steps of one day: rows (S, I, R) for day 0 to `days`."""
    s, i, r = start
    n = s + i + r
    rows = [(s, i, r)]
    for _ in range(days):
        new, well, lost = beta * s * i / n, gamma * i, omega * r
        s, i, r = s - new + lost, i + new - well, r + well - lost
        rows.append((s, i, r))
    return np.array(rows)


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


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    return sh.place(np.asarray(pts, dtype=float), (x, y), angle, s, mirror)


def cricket(c, x, y, s, colour="plastid", width=0.7):
    """A tree cricket from the side, head to the left: slender, with long feelers and raised wings."""
    put = lambda q: at(q, x, y, s)      # noqa: E731
    pale = tint(colour, 0.55)
    c.spline(put([(-0.35, 0.0), (-0.2, 0.09), (0.15, 0.08), (0.45, 0.0), (0.15, -0.07), (-0.2, -0.07)]), closed=True, fill=pale, color="ink", width=width)
    c.spline(put([(-0.18, 0.1), (0.0, 0.42), (0.28, 0.52), (0.3, 0.32), (0.1, 0.1)]), closed=True, fill="white", color="ink", width=width)
    for q in ((0.02, 0.33), (0.12, 0.42)):
        c.path(put([(-0.1, 0.12), q]), color="ink", width=width * 0.6)
    c.spline(put([(-0.35, 0.02), (-0.42, 0.08), (-0.52, 0.03), (-0.5, -0.06), (-0.38, -0.06)]), closed=True, fill=pale, color="ink", width=width)
    c.circle(at([(-0.46, 0.02)], x, y, s)[0], 0.018 * s, color=None, fill="ink", n=8)
    c.spline(put([(-0.5, 0.06), (-0.75, 0.3), (-1.0, 0.34)]), color="ink", width=width * 0.7)
    c.spline(put([(-0.5, 0.04), (-0.8, 0.18), (-1.05, 0.12)]), color="ink", width=width * 0.7)
    c.path(put([(-0.28, -0.06), (-0.38, -0.24), (-0.5, -0.26)]), color="ink", width=width)
    c.path(put([(-0.12, -0.06), (-0.14, -0.24), (-0.24, -0.27)]), color="ink", width=width)
    c.path(put([(0.05, -0.04), (0.3, 0.2), (0.42, -0.26), (0.52, -0.27)]), color="ink", width=width * 1.2)

