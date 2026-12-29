"""Helpers shared by the figures of B1, Chapter 10, "Three domains of life". One unit of a drawing is one inch on the page."""

import os
import math
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
DATA = Path(__file__).resolve().parents[2] / "data" / "B1" / "twelve-rrna" / "extract"
GREY = tint("ink", 0.42)
MID = tint("ink", 0.62)
PALE = tint("muted", 0.80)
SHADE = tint("accent", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def tt(c, x, y, letter, color="ink"):
    c.text((x, y), r"\texttt{" + letter + "}", color=color)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def rod(c, x, y, long, wide, angle=0.0, bend=0.0, fill=PALE, edge="ink", width=0.8):
    """A rod with round ends, its middle at (x, y). `bend` lifts the middle, as a part of the length."""
    t = np.linspace(-0.5, 0.5, 40)
    p = np.stack([t * (long - wide), bend * long * (1 - 4 * t**2)], axis=1)
    nr = sh.normals(p) * wide / 2
    d0, d1 = p[0] - p[1], p[-1] - p[-2]

    def cap(q, d):
        a0 = math.atan2(d[1], d[0])
        a = np.linspace(a0 - math.pi / 2, a0 + math.pi / 2, 14)
        return q + wide / 2 * np.stack([np.cos(a), np.sin(a)], axis=1)

    if d1[0] * nr[-1][1] - d1[1] * nr[-1][0] < 0:
        nr = -nr
    pts = np.vstack([p - nr, cap(p[-1], d1), (p + nr)[::-1], cap(p[0], d0)])
    a = math.radians(angle)
    r = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    c.polygon(pts @ r + np.array([x, y]), fill=fill, color=edge, width=width)


def armed(c, x, y, s, fill=PALE, edge="ink", width=0.8):
    """A small ball with long arms that branch, as Promethearchaeum has. The ball is 0.36 s wide."""
    for a, b, f in ((25, 0.62, 1), (75, 0.52, -1), (150, 0.66, 1), (215, 0.55, -1), (300, 0.62, 1)):
        a = math.radians(a)
        d, o = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        m = np.array([x, y])
        c.spline([m, m + d * 0.32 * s + o * f * 0.05 * s, m + d * b * s], color=edge, width=1.4, cap="round")
        c.spline([m + d * 0.36 * s + o * f * 0.045 * s, m + d * 0.46 * s + o * f * 0.12 * s, m + d * 0.52 * s + o * f * 0.20 * s], color=edge, width=1.0, cap="round")
    c.polygon(oval(x, y, 0.18 * s), fill=fill, color=edge, width=width)


def nucleated(c, x, y, s, fill=PALE, edge="ink", width=0.8):
    """A cell with a nucleus and two mitochondria, s wide."""
    c.polygon(sh.blob(0.5 * s, 0.38 * s, rough=0.05, rs=sh.rng("b1-10", "cell"), n=60) + np.array([x, y]), fill=fill, color=edge, width=width)
    c.polygon(oval(x - 0.08 * s, y + 0.02 * s, 0.17 * s, 0.15 * s), fill=GREY, color=edge, width=width)
    for u, v, a in ((0.27, 0.12, 40), (0.20, -0.19, -20)):
        rod(c, x + u * s, y + v * s, 0.19 * s, 0.085 * s, a, fill="white", edge=edge, width=0.6)
