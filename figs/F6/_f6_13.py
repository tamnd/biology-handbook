"""Helpers shared by the figures of F6, Chapter 13, "Speed". One unit of a drawing is one inch on the page.

A letter of DNA stands on a light tint of its colour (A, C, G, T are the series colours 1 to 4). A value in memory is a box
with its name above it. A map is a cabinet of drawers, and a worker is a head with shoulders.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

NEW = tint("accent", 0.80)
CARD = tint("ink", 0.94)
GONE = tint("ink", 0.86)
WOOD = tint("membrane", 0.62)
DARK = tint("membrane", 0.25)
BASE = {"A": tint("series1", 0.80), "C": tint("series2", 0.80), "G": tint("series3", 0.80), "T": tint("series4", 0.80)}
SKIN = tint("membrane", 0.70)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def code(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0, mirror=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def oval(x, y, a, b, n=30):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def rect(c, x, y, wide, high, **kw):
    """A rectangle with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], **kw)


def tile(c, x, y, letter, wide=0.30, high=0.30, frame=0.6, edge=None, pale=False):
    """One letter of DNA on the tint of its colour; (x, y) is the lower left corner."""
    rect(c, x, y, wide, high, fill="white" if pale else BASE[letter], color=edge or tint("ink", 0.55), width=frame)
    code(c, x + wide / 2, y + high / 2, letter, color="muted" if pale else "ink")


def drawer(c, x, y, wide, high, k=1.0, out=False, name=""):
    """One drawer of a cabinet from the front. An open one shows its dark inside, and its front stands lower."""
    if out:
        rect(c, x, y, wide, high, fill=tint("ink", 0.35), color="ink", width=0.8 * k)
        rect(c, x - 0.02 * k, y - 0.30 * high, wide + 0.04 * k, 0.78 * high, fill=tint("membrane", 0.78), color="ink", width=1.0 * k)
        v = y - 0.30 * high + 0.39 * high
    else:
        rect(c, x + 0.02 * k, y + 0.02 * k, wide - 0.04 * k, high - 0.04 * k, fill=tint("membrane", 0.70), color="ink", width=0.7 * k)
        v = y + high / 2
    if name:
        say(c, x + wide / 2, v, name)
    else:
        c.circle((x + wide / 2, v), 0.022 * k, fill="ink", color=None, n=16)


def worker(c, x, y, s=0.5, shirt=None, k=1.0):
    """A worker seen from the front: a head with hair on shoulders. (x, y) is the middle of the lower edge, s the height."""
    q = put(x, y, s)
    body = sh.spline([(-0.46, 0.0), (-0.42, 0.28), (-0.20, 0.42), (0.20, 0.42), (0.42, 0.28), (0.46, 0.0)], 6)
    c.polygon(q(body), fill=shirt or tint("water", 0.55), color="ink", width=0.9 * k)
    c.polygon(q(oval(0, 0.68, 0.22, 0.27)), fill=SKIN, color="ink", width=0.8 * k)
    c.polygon(q(sh.spline([(-0.235, 0.66), (-0.21, 0.90), (0, 1.0), (0.21, 0.90), (0.235, 0.66), (0.16, 0.80), (0, 0.84), (-0.16, 0.80)], 5, closed=True)), fill=tint("ink", 0.20), color="ink", width=0.5 * k)


def watch(c, x, y, r, k=1.0):
    """A stopwatch with one hand."""
    rect(c, x - 0.16 * r, y + r, 0.32 * r, 0.28 * r, fill=tint("ink", 0.55), color="ink", width=0.8 * k)
    c.circle((x, y), r, fill="white", color="ink", width=1.4 * k)
    for a in range(0, 360, 30):
        p, q = sh.polar_point(0.86 * r, a), sh.polar_point(0.70 * r, a)
        c.segment((x + p[0], y + p[1]), (x + q[0], y + q[1]), color="muted", width=0.7 * k)
    t = np.radians(np.linspace(90, -20, 20))
    c.polygon([(x, y)] + [(x + 0.62 * r * np.cos(a), y + 0.62 * r * np.sin(a)) for a in t], fill=NEW, color=None)
    p = sh.polar_point(0.66 * r, -20)
    c.segment((x, y), (x + p[0], y + p[1]), color="accent", width=1.5 * k)


def ring(c, x, y, r, n, dot=0.05, width=0.7, color="accent"):
    """n dots on a circle, each joined with each other dot. Gives the number of lines."""
    pts = [np.array([x, y]) + sh.polar_point(r, 90 + 360 * i / n) for i in range(n)]
    lines = [(i, j) for i in range(n) for j in range(i)]
    for i, j in lines:
        c.segment(pts[i], pts[j], color=color, width=width)
    for p in pts:
        c.circle(p, dot, fill="ink", color="white", width=0.5, n=24)
    return len(lines)


def hops(c, xs, y, high, color="ink", width=1.0, dash="solid"):
    """Arcs from each place to the next, with a small arrow tip at the end of each."""
    for a, b in zip(xs, xs[1:]):
        t = np.linspace(0.04, 0.96, 14)
        c.path(np.stack([a + (b - a) * t, y + high * 4 * t * (1 - t)], axis=1), color=color, width=width, dash=dash, arrow="->")
