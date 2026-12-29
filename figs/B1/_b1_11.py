"""B1, Chapter 11: the parts that several figures of the chapter share."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

PALE = tint("ink", 0.92)
GREY = tint("ink", 0.80)
SHADE = tint("ink", 0.66)
MID = tint("ink", 0.42)
SOIL = tint("membrane", 0.74)
WATER = tint("water", 0.84)
GREEN = tint("plastid", 0.45)
BROWN = tint("membrane", 0.42)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def number(c, x, y, n, r=0.105):
    """A number in a white circle."""
    c.circle((x, y), r, fill="white", color="ink", width=0.8)
    c.text((x, y), str(n), pos="center")


def rod(c, x, y, long, wide, angle=0.0, fill=GREY, color="ink", width=0.8):
    c.polygon(sh.place(sh.capsule(long, wide, 90), (x, y), angle), fill=fill, color=color, width=width)


def wavy(p, angle, long, high=0.03, waves=2.0, n=50, grow=True):
    """A wavy tail that starts at p."""
    s = np.linspace(0, 1, n)
    y = high * np.sin(2 * math.pi * waves * s) * (np.minimum(1, 3 * s) if grow else 1)
    return sh.place(np.stack([long * s, y], axis=1), p, angle)


def comma(c, x, y, long, wide, angle=0.0, tail=0.0, fill="ink", color="ink", width=0.6):
    """A curved small cell; its front points to the right at angle 0, and the tail leaves at the rear."""
    s = np.linspace(-0.5, 0.5, 24)
    line = np.stack([long * s, -0.9 * long * s * s + 0.1 * long], axis=1)
    if tail:
        c.path(wavy(sh.place(line[:1], (x, y), angle)[0], angle + 180, tail, 0.028, 1.6), color=color, width=0.8)
    c.polygon(sh.place(sh.tube(line, wide), (x, y), angle), fill=fill, color=color, width=width)


def curl(c, x, y, a, b, seed=1, n=9, color="dna", width=0.8):
    """A loose tangled loop for the DNA, inside the oval with the half axes a and b."""
    t = np.linspace(0, 2 * math.pi, 40 * n)
    u = 0.60 * np.cos(2 * t + seed) + 0.38 * np.cos(n * t + 2.1 * seed)
    v = 0.60 * np.sin(3 * t) + 0.38 * np.sin((n + 2) * t + seed)
    c.path(np.stack([x + a * u, y + b * v], axis=1), color=color, width=width)


def screw_line(p, q, pitch, high, n=14):
    p, q = np.asarray(p, float), np.asarray(q, float)
    long = float(np.hypot(*(q - p)))
    m = max(60, int(long / pitch * n))
    s = np.linspace(0, long, m)
    ang = math.degrees(math.atan2(*(q - p)[::-1]))
    return sh.place(np.stack([s, high * np.sin(2 * math.pi * s / pitch)], axis=1), p, ang)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)
