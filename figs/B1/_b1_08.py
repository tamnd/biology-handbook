"""Helpers shared by the figures of B1, Chapter 8, "Kill, stop or keep out". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "B1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
MIDDLE = tint("accent", 0.55)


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


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    p = sh.blob(a, b or a, rough=0, n=n)
    t = math.radians(angle)
    return p @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]) + np.array([x, y])


def rod(x, y, length, thick, angle=0.0, n=14):
    """The outline of a rod with round ends, `length` long in all."""
    r = thick / 2
    h = max(length / 2 - r, 0)
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    right = np.stack([h + r * np.cos(t), r * np.sin(t)], axis=1)
    p = np.vstack([right, -right])
    a = math.radians(angle)
    return p @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + [x, y]


def cell(c, x, y, length=0.20, thick=0.08, angle=0.0, fill=GREY, color="ink", width=0.7):
    c.polygon(rod(x, y, length, thick, angle), fill=fill, color=color, width=width)


def spore(c, x, y, a=0.07, angle=0.0, width=1.3):
    """A spore from outside: an oval with a thick dark coat and a pale core."""
    c.polygon(oval(x, y, a, a * 0.62, angle=angle), fill="white", color="ink", width=width)
    c.polygon(oval(x, y, a * 0.45, a * 0.25, angle=angle, n=24), fill="accent", color=None)


def dead(c, x, y, length=0.42, thick=0.15, angle=0.0):
    """A dead cell: a faded rod with a gap in its outline and a few bits that have run out."""
    p = rod(x, y, length, thick, angle, n=14)
    c.polygon(p, fill=FAINT, color=None)
    q = np.vstack([p, p[:1]])
    c.path(list(q[3:19]), color="muted", width=0.8)
    c.path(list(q[21:28]), color="muted", width=0.8)


def sheet(c, x0, x1, top, thick, gap, step, fill=PALE, start=None):
    """A sheet cut across with straight gaps. Gives back the middles of the gaps."""
    mids = []
    x = x0
    m = x0 + (step / 2 if start is None else start)
    while m < x1 - gap:
        c.polygon([(x, top - thick), (m - gap / 2, top - thick), (m - gap / 2, top), (x, top)], fill=fill, color="ink", width=0.8)
        mids.append(m)
        x = m + gap / 2
        m += step
    c.polygon([(x, top - thick), (x1, top - thick), (x1, top), (x, top)], fill=fill, color="ink", width=0.8)
    return mids


def wavy(c, a, b, n=6, amp=0.035, color="accent", width=1.4):
    """A wavy arrow from a to b."""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    u = d / np.hypot(*d)
    v = np.array([-u[1], u[0]])
    t = np.linspace(0, 0.86, 90)
    p = a + t[:, None] * d + (amp * np.sin(2 * math.pi * n * t))[:, None] * v
    c.path(list(p), color=color, width=width)
    c.arrow(tuple(a + 0.86 * d), tuple(b), color=color, width=width)
