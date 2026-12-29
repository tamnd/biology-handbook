"""Shared helpers for the figures of E4, Chapter 1, Clocks in rocks. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. The past lies on the left or at the bottom. The four tints of ERA keep
one meaning in the whole volume: all time before the Paleozoic, the Paleozoic, the Mesozoic, the Cenozoic."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
LINE = 0.165                    # the distance of two lines of one label
ERA = {"old": tint("muted", 0.72), "paleozoic": tint("membrane", 0.58), "mesozoic": tint("plastid", 0.62),
       "cenozoic": tint("rna", 0.55)}
GREY = [tint("muted", 0.5), tint("muted", 0.72), tint("muted", 0.6), tint("muted", 0.8), tint("muted", 0.55)]
RED = tint("accent", 0.5)
RED2 = tint("accent", 0.62)
SEA = tint("water", 0.72)
ASH = tint("rna", 0.72)
SHALE = tint("ink", 0.2)
SILVER = tint("ink", 0.3)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6, color="ink", dash="solid"):
    c.path(list(pts), color=color, width=width, dash=dash)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def ripple(x0, x1, y, high=0.02, seed=1, n=9):
    """A line from x0 to x1 that is not quite straight, like the top of a bed."""
    r = sh.rng("e4-01", seed)
    xs = np.linspace(x0, x1, n)
    ys = y + high * (2 * r.rand(n) - 1)
    return curve(np.stack([xs, ys], axis=1), n=6)


# ------------------------------------------------------------------------------------------------ graptolites
def two_rows(c, x, y, high, wide=0.2, cups=9, fill=SILVER, edge="ink", width=0.5, turn=0.0):
    """A straight colony with a row of cups on each side, tip down, its middle at (x, y). wide is a share of high."""
    low, step = -0.5 * high, 0.88 * high / cups
    right = [(0.0, low)]
    for k in range(cups):
        g = 0.5 * wide * high * min(1.0, 0.45 + 0.2 * k)
        y0 = low + 0.03 * high + k * step
        right += [(0.45 * g, y0), (1.0 * g, y0 + 0.75 * step), (0.52 * g, y0 + 0.9 * step)]
    top = right[-1][1]
    pts = right + [(0.0, top + 0.01 * high)] + [(-a, b + 0.35 * step) for a, b in reversed(right[1:])]
    pts = [(a, min(b, top + 0.01 * high)) for a, b in pts]
    put = lambda q: sh.place(np.array(q, float), (x, y), turn, 1.0, False)  # noqa: E731
    c.path(put([(0, top), (0, 0.5 * high)]), color=edge if edge else fill, width=max(width, 0.6))
    c.polygon(put(pts), fill=fill, color=edge, width=width)


def one_row(c, line, cup, fill=SILVER, edge="ink", width=0.5, side=1, hook=0.5, first=0.35):
    """A colony along the line `line` with one row of hooked cups on one side. cup is the length of a cup."""
    n = max(4, int(sh.length(np.array(line, float)) / (0.72 * cup)))
    p = sh.resample(np.array(line, float), n + 1)
    t, m = sh.tangents(p), side * sh.normals(p)
    back = 0.16 * cup
    out = [tuple(p[0] - back * m[0])]
    for k in range(n):
        g = cup * min(1.0, first + 0.12 * k)
        d = t[k]
        a = p[k] + 0.12 * cup * m[k]
        b = p[k] + 0.95 * g * m[k] + 0.55 * cup * d
        h = p[k] + 1.02 * g * m[k] + (0.55 - hook * 0.55) * cup * d
        e = p[k] + 0.35 * g * m[k] + 0.68 * cup * d
        out += [tuple(a), tuple(h), tuple(b), tuple(e)]
    out += [tuple(p[-1] + 0.1 * cup * m[-1])]
    out += [tuple(q) for q in (p - back * m)[::-1]]
    c.polygon(out, fill=fill, color=edge, width=width)


def comb(c, x, y, high, **kw):
    """The curved colony with one row of hooked cups on the outer side."""
    a = np.radians(np.linspace(205, 20, 40))
    r = 0.36 * high * np.linspace(0.75, 1.25, 40)
    line = np.stack([x - 0.02 * high + r * np.cos(a), y - 0.12 * high + r * 1.15 * np.sin(a)], axis=1)
    one_row(c, line, 0.17 * high, side=1, **kw)


def spiral(c, x, y, high, turns=2.0, **kw):
    """The colony in a spiral, seen from the side that shows its turns."""
    a = np.linspace(0, 2 * math.pi * turns, 120)
    r = 0.36 * high * (0.16 + 0.84 * a / a[-1])
    line = np.stack([x + r * np.cos(a + 0.6), y + r * np.sin(a + 0.6)], axis=1)
    one_row(c, line, 0.13 * high, side=-1, first=0.5, **kw)


KINDS = [lambda c, x, y, h, **kw: two_rows(c, x, y, h, wide=0.22, cups=8, **kw),
         lambda c, x, y, h, **kw: two_rows(c, x, y, h, wide=0.1, cups=11, **kw),
         comb, spiral]


# ------------------------------------------------------------------------------------------------ zircon
def zircon(long, wide, tip=0.24):
    """The outline of a whole crystal of zircon, a column with a roof at each end, its middle at (0, 0)."""
    a, b, t = long / 2, wide / 2, tip * long
    return np.array([(-a, 0.0), (-a + t, b), (a - t, b), (a, 0.0), (a - t, -b), (-a + t, -b)])


def lattice(c, x, y, wide, high, lead_atoms, cols=8, rows=8, r=0.05, width=0.8, color="ink"):
    """cols x rows small circles, filled for uranium and hollow for the numbers in lead_atoms."""
    for k in range(cols * rows):
        px = x + wide * ((k % cols + 0.5) / cols - 0.5)
        py = y + high * ((k // cols + 0.5) / rows - 0.5)
        if k in lead_atoms:
            c.circle((px, py), r, fill="white", color=color, width=width, n=24)
        else:
            c.circle((px, py), r, fill=color, color=color, width=width, n=24)
