"""Helpers shared by the figures of B1, Chapter 9, "Genes of microbes". One unit of a drawing is one inch on the page.

The colours keep one meaning in the chapter: blue is the DNA that a cell had from its mother cell, and the accent colour, always a
thicker line or a filled block, is the DNA or the gene that comes from somewhere else. The DNA of a phage is a grey dashed line.
"""

import csv
import math
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.86)
FAINT = tint("muted", 0.93)
SHADE = tint("accent", 0.82)
SEA = tint("water", 0.86)
DATA = Path(__file__).resolve().parents[2] / "data" / "B1" / "ecoli-genome" / "extract"
GENOME = 4_641_652


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def rows(name):
    with open(DATA / f"{name}.csv", newline="") as f:
        return list(csv.DictReader(f))


def turn(pts, x, y, angle=0.0):
    return sh.place(np.asarray(pts, float), (x, y), angle, 1.0)


def oval(x, y, a, b=0.0, n=72):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + (b or a) * np.sin(t)], axis=1)


# ------------------------------------------------------------------------------------------------ a cell and its DNA
def cell(c, x, y, long=1.15, wide=0.52, angle=0.0, fill=FAINT, edge="ink", width=1.1, dash="solid", inner=True):
    """A rod with an outer line and a thin inner line."""
    c.polygon(turn(sh.capsule(long, wide, n=120), x, y, angle), fill=fill, color=edge, width=width, dash=dash)
    if inner:
        c.polygon(turn(sh.capsule(long - 0.07, wide - 0.07, n=120), x, y, angle), color="muted", width=0.4)


def ring(x, y, a, b, angle=0.0, lobes=9, amp=0.13, n=360):
    """A closed wavy loop inside a cell: the chromosome as a sign, far shorter than the real one."""
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    r = 1 - amp + amp * np.cos(lobes * t)
    p = np.stack([a * r * np.cos(t), b * r * np.sin(t)], axis=1)
    return turn(p, x, y, angle)


def loop(c, p, gene=None, color="dna", width=1.0, mark="accent", old=None):
    """The loop p, with one stretch gene=(i, j) of its points drawn thick in the mark colour, or old in its own colour."""
    c.polygon(p, color=color, width=width)
    for part, col in ((gene, mark), (old, color)):
        if part:
            i, j = part
            q = np.take(p, range(i, j), axis=0, mode="wrap")
            c.path(q, color=col, width=3.2)


def circle_dna(c, x, y, r, color="accent", width=1.6, second=True):
    c.circle((x, y), r, color=color, width=width)
    if second:
        c.circle((x, y), r - 0.035, color=color, width=0.7)


def ladder(c, p, q, color="accent", width=1.4, gap=0.05, rungs=10, second=True):
    """A straight piece of double DNA from p to q, two lines with rungs."""
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.hypot(*(q - p))
    o = np.array([-d[1], d[0]]) * gap / 2
    c.segment(p + o, q + o, color=color, width=width)
    if second:
        c.segment(p - o, q - o, color=color, width=width)
        for u in np.linspace(0.04, 0.96, rungs):
            m = p + u * (q - p)
            c.segment(m + o, m - o, color=color, width=0.5)


# ------------------------------------------------------------------------------------------------ a phage
def phage(c, x, y, s=0.4, angle=0.0, load=None, color="ink", fill="white", tail=True, wide=0.9):
    """A phage with a head, a tail and fibres; angle=0 has the tail down. load is the colour of the DNA in the head."""
    f = lambda pts: turn(np.asarray(pts, float) * s, x, y, angle)
    if tail:
        c.polygon(f([(-0.045, -0.20), (0.045, -0.20), (0.045, -0.62), (-0.045, -0.62)]), fill=fill, color=color, width=wide * 0.8)
        for m in (1, -1):
            c.path(f([(m * 0.04, -0.60), (m * 0.20, -0.46), (m * 0.30, -0.70)]), color=color, width=wide * 0.7)
        c.path(f([(-0.09, -0.63), (0.09, -0.63)]), color=color, width=wide * 1.4)
    c.polygon(f([(0.27 * math.sin(k * math.pi / 3), 0.10 + 0.30 * math.cos(k * math.pi / 3)) for k in range(6)]), fill=fill, color=color, width=wide)
    if load:
        t = np.linspace(0, 4 * math.pi, 60)
        r = np.linspace(0.05, 0.155, 60)
        p = f(np.stack([r * np.cos(t), 0.10 + r * np.sin(t)], axis=1))
        c.path(p, color=load, width=1.5 if load == "accent" else 0.9)


def dish(c, x, y, r, colonies=(), squash=0.42, fill="white"):
    """A dish of agar seen from the side and above, with colonies at places inside the unit circle."""
    c.polygon(oval(x, y - 0.045, r, r * squash), fill="white", color="ink", width=0.8)
    c.polygon(oval(x, y, r, r * squash), fill="white", color="ink", width=0.8)
    c.polygon(oval(x, y, r * 0.92, r * 0.92 * squash), fill=FAINT, color="muted", width=0.4)
    for u, v in colonies:
        c.polygon(oval(x + u * r * 0.76, y + v * r * 0.74 * squash, 0.036, 0.026, n=16), fill="ink", color=None)


def spots(n, seed=3, apart=0.24):
    rs, out = sh.rng("b1-09", seed), []
    while len(out) < n:
        p = rs.uniform(-1, 1, 2)
        if np.hypot(*p) < 1 and all(np.hypot(*(p - q)) > apart for q in out):
            out.append(p)
    return out


def rod(c, x, y, long=0.15, wide=0.055, angle=0.0, fill="ink"):
    c.polygon(turn(sh.capsule(long, wide, n=20), x, y, angle), fill=fill, color="ink", width=0.5)
