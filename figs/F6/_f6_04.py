"""Helpers shared by the figures of F6, Chapter 4, "Functions". One unit of a drawing is one inch on the page.

A function is a grey box with round corners and its name in the font of the program. A value in memory is a white box with
square corners and its name above it. The accent marks the value or the cell that the reader has to follow. The letters of
DNA have the series colours only in the figure without an accent.
"""

import re

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import FILL, MAIN

GLASS = tint("ink", 0.93)
STEP = tint("ink", 0.88)
CASE = tint("ink", 0.72)
YEAST = tint("accent", 0.50)
HOT = tint("accent", 0.82)
ROD = tint("membrane", 0.50)
EGG = tint("water", 0.72)
LETTER = {"A": "series1", "C": "series2", "G": "series3", "T": "series4"}


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def code(c, x, y, words, pos="center", color="ink"):
    """Text of a program or of its output. The empty group keeps the point of a number in each language, as printed."""
    words = re.sub(r"(?<=\d)\.(?=\d)", "{}.", words)
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s)


def lead(c, *pts):
    """A thin line from a label to a part."""
    c.path(list(pts), color="muted", width=0.6)


def bent(c, *pts, color="ink", width=1.2):
    c.spline(list(pts), color=color, width=width, arrow="->")


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=1.0, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, dash=dash)


def box(c, x, y, wide, tall, value="", name="", fill="white", k=1.0, color="ink", dash="solid"):
    """A value in memory: a box with its name above; (x, y) is the middle of the box."""
    rect(c, x - wide / 2, y - tall / 2, x + wide / 2, y + tall / 2, fill, color, 1.1 * k, dash)
    if value:
        code(c, x, y, value)
    if name:
        code(c, x, y + tall / 2 + 0.11, name)


def step(c, x, y, wide, tall, name="", fill=STEP, color="ink", k=1.0):
    """A function: a box with round corners; (x, y) is its middle."""
    c.rounded_rect(x - wide / 2, y - tall / 2, x + wide / 2, y + tall / 2, 0.08, fill=fill, color=color, width=1.1 * k)
    if name:
        code(c, x, y, name)



def strike(c, x, y, wide):
    """A line through a number that no longer holds."""
    c.segment((x - wide / 2, y - 0.055), (x + wide / 2, y + 0.055), color="accent", width=1.4)


# ------------------------------------------------------------------------------------------------ cells
def yeast(c, x, y, r, angle=0.0, bud=0.0, k=1.0, fill=YEAST):
    """A yeast cell of radius r from outside; bud is the size of its bud as a share of r, and angle is the way it looks."""
    q = put(x, y, r, angle)
    if bud:
        c.polygon(q(sh.blob(bud, 0.94 * bud, 0.0, n=36) + (0, 0.90 + 0.86 * bud)), fill=fill, color="ink", width=0.8 * k)
    c.polygon(q(sh.blob(0.97, 1.0, 0.0, n=48)), fill=fill, color="ink", width=0.8 * k)
    t = np.linspace(1.9, 2.75, 10)
    c.path(np.stack([x + 0.68 * r * np.cos(t), y + 0.68 * r * np.sin(t)], axis=1), color="white", width=1.2 * k)



def ball(c, x, y, r, k=1.0, fill=ROD):
    """A round bacterium."""
    c.circle((x, y), r, n=40, fill=fill, color="ink", width=0.8 * k)


def egg(c, x, y, r, k=1.0, coat=True):
    """A human egg cell, with its clear coat and its nucleus."""
    if coat:
        c.circle((x, y), 1.16 * r, fill=tint("water", 0.90), color="ink", width=0.6 * k)
    c.circle((x, y), r, fill=EGG, color="ink", width=1.0 * k)
    c.circle((x + 0.22 * r, y + 0.14 * r), 0.24 * r, n=48, fill=tint("dna", 0.72), color="dna", width=0.8 * k)
    rs = sh.rng("yolk", 4)
    spots = [p for p in rs.uniform(-0.85, 0.85, (90, 2)) if np.hypot(*p) < 0.86 and np.hypot(p[0] - 0.22, p[1] - 0.14) > 0.32]
    c.stipple(np.array(spots) * r + (x, y), 0.022 * r, color=tint("water", 0.25), layer=MAIN)


def flask(c, x, y, tall, level=0.42, k=1.0, cells=10, seed=1):
    """A conical flask with a culture of yeast; (x, y) is the middle of its foot."""
    b, n, neck = 0.40 * tall, 0.11 * tall, 0.66 * tall
    def edge(h):
        return b + (n - b) * min(h / neck, 1.0)
    h = level * tall
    c.polygon([(x - b + 0.01, y), (x + b - 0.01, y), (x + edge(h), y + h), (x - edge(h), y + h)], fill=tint("water", 0.80), color=None)
    rs = sh.rng("flask", seed)
    done = []
    for u, v in rs.uniform((-1, 0.08), (1, 0.92), (600, 2)):
        yy = y + v * h
        xx = x + u * (edge(v * h) - 0.035)
        if len(done) < cells and all(np.hypot(xx - p, yy - q) > 0.062 for p, q in done) and yy > y + 0.03 and yy < y + h - 0.03:
            done.append((xx, yy))
            c.circle((xx, yy), 0.024, n=20, fill=YEAST, color="ink", width=0.5 * k)
    c.path([(x - n, y + tall), (x - n, y + neck), (x - b, y), (x + b, y), (x + n, y + neck), (x + n, y + tall)], color="ink", width=1.2 * k)
    c.segment((x - 1.25 * n, y + tall), (x + 1.25 * n, y + tall), color="ink", width=1.8 * k)


def dish(c, x, y, wide, seed=1, cells=6, k=1.0):
    """A dish seen from the side and above with colonies; (x, y) is its middle."""
    a, b = wide / 2, 0.17 * wide
    t = np.linspace(0, 2 * np.pi, 72)
    ring = np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)
    low = np.linspace(np.pi, 2 * np.pi, 36)
    wall = np.vstack([[(x - a, y)], np.stack([x + a * np.cos(low), y - 0.12 * wide + b * np.sin(low)], axis=1), [(x + a, y)]])
    c.polygon(wall, fill=GLASS, color="ink", width=1.0 * k)
    c.polygon(ring, fill=tint("membrane", 0.80), color="ink", width=1.0 * k)
    for i in range(cells):
        u, r = 2.4 * i + seed, 0.78 * np.sqrt((i + 0.3) / cells)
        c.polygon(sh.blob(0.055 * wide, 0.036 * wide, 0.0, n=20) + (x + a * r * np.cos(u), y + b * r * np.sin(u)), fill=YEAST, color="ink", width=0.6 * k)


# ------------------------------------------------------------------------------------------------ things
def strand(c, x, y, letters, size, colours=None, k=1.0):
    """A strand of DNA as a row of letter boxes; (x, y) is the lower left corner. colours maps a letter to a fill."""
    xs = [x + (i + 0.5) * size for i in range(len(letters))]
    c.segment((x - 0.08, y + size / 2), (x + len(letters) * size + 0.08, y + size / 2), color="ink", width=1.5 * k, layer=FILL)
    for v, l in zip(xs, letters):
        rect(c, v - size / 2, y, v + size / 2, y + size, (colours or {}).get(l, "white"), width=0.8 * k)
        code(c, v, y + size / 2, l)
    return xs


def sheet(c, x, y, wide, tall, seed=0, k=1.0):
    """A sheet with a table of measurements as short grey marks; (x, y) is its lower left corner."""
    f = 0.24 * tall
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall - f), (x + wide - f, y + tall), (x, y + tall)], fill="white", color="ink", width=0.9 * k)
    c.polygon([(x + wide - f, y + tall), (x + wide - f, y + tall - f), (x + wide, y + tall - f)], fill=CASE, color="ink", width=0.7 * k)
    rs = sh.rng("sheet", seed)
    for j in range(3):
        for i in range(3):
            u, v = x + wide * (0.13 + 0.26 * i), y + tall * (0.62 - 0.19 * j)
            c.segment((u, v), (u + wide * rs.uniform(0.10, 0.19), v), color="muted", width=1.2 * k)


def coil(c, x, y, long, r, turns, angle=0.0, right=True, color="ink", k=1.0):
    """One coil round an axis through (x, y); the axis stands upright at angle 0. In a right-handed coil the parts in
    front climb to the right."""
    q = put(x, y, 1.0, angle)
    n = int(60 * turns)
    s = np.linspace(0, 1, n)
    a = 2 * np.pi * turns * s
    pts = np.stack([(1 if right else -1) * r * np.cos(a), long * (s - 0.5)], axis=1)
    near = np.sin(a) < 0
    for front in (False, True):
        keep = near if front else ~near
        run = []
        for i in range(n):
            if keep[i]:
                run.append(pts[i])
            if (not keep[i] or i == n - 1) and run:
                if len(run) > 1:
                    if front:
                        c.path(q(run), color="white", width=6.2 * k)
                    c.path(q(run), color=tint(color, 0.0 if front else 0.58), width=(3.6 if front else 2.6) * k)
                run = []


def envelope(c, x, y, wide, tall, k=1.0):
    """An open envelope with a letter that looks out; (x, y) is its lower left corner."""
    m = x + wide / 2
    c.polygon([(x, y + tall), (x + wide, y + tall), (m, y + 1.6 * tall)], fill=CASE, color="ink", width=1.0 * k)
    rect(c, x + 0.12 * wide, y + 0.4 * tall, x + 0.88 * wide, y + 1.42 * tall, width=0.8 * k)
    for i, v in enumerate((1.24, 1.07, 0.90)):
        c.segment((x + 0.22 * wide, y + v * tall), (x + (0.78, 0.66, 0.50)[i] * wide, y + v * tall), color="accent" if i == 0 else "muted", width=1.3 * k)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall), (m, y + 0.42 * tall), (x, y + tall)], fill=GLASS, color="ink", width=1.0 * k)


def question(c, x, y, wide, tall, words, k=1.0):
    """A question of the program: a box with pointed ends; (x, y) is its middle."""
    a, b, e = wide / 2, tall / 2, 0.14
    c.polygon([(x - a, y), (x - a + e, y - b), (x + a - e, y - b), (x + a, y), (x + a - e, y + b), (x - a + e, y + b)], fill=GLASS, color="ink", width=1.1 * k)
    code(c, x, y, words)
