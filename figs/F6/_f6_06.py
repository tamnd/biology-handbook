"""Helpers shared by the figures of F6, Chapter 6, "Tests". One unit of a drawing is one inch on the page.

The four DNA letters have the first four series colours as light tints, and the letter is always printed too. The accent
colour marks a fault, or the one thing that a figure is about.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

GLASS = tint("ink", 0.94)
CASE = tint("ink", 0.72)
BRASS = tint("membrane", 0.55)
LEAF = tint("plastid", 0.62)
BASE = {"A": "series1", "C": "series2", "G": "series3", "T": "series4"}


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0, mirror=False):
    return lambda pts: sh.place(np.asarray(pts, float) * ((-1, 1) if mirror else (1, 1)), (x, y), angle, s)


def tick(c, x, y, s=0.16, color="ink", width=1.8):
    """The sign for right, about s wide with its middle at (x, y)."""
    c.path(put(x, y, s)([(-0.5, 0.02), (-0.15, -0.36), (0.5, 0.45)]), color=color, width=width)


def cross(c, x, y, s=0.15, color="accent", width=1.8):
    c.segment((x - s / 2, y - s / 2), (x + s / 2, y + s / 2), color=color, width=width)
    c.segment((x - s / 2, y + s / 2), (x + s / 2, y - s / 2), color=color, width=width)


def tile(c, x, y, letter, s=0.27, k=1.0):
    """One DNA letter on a small tile with its middle at (x, y)."""
    c.rounded_rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, 0.04, fill=tint(BASE[letter], 0.78), color=BASE[letter], width=0.8 * k)
    c.text((x, y), r"\strut\textbf{" + letter + "}")


def balance(c, x, y, s=1.0, k=1.0, weight=True):
    """A balance from the front, 1.0 s wide, with its foot at (x, y). Gives back the glass of its display."""
    q = put(x, y, s)
    c.polygon(q([(-0.36, 0.07), (0.36, 0.07), (0.44, 0.0), (-0.44, 0.0)]), fill=CASE, color="ink", width=0.9 * k)
    c.polygon(q([(-0.30, 0.34), (0.30, 0.34), (0.42, 0.07), (-0.42, 0.07)]), fill=tint("ink", 0.85), color="ink", width=0.9 * k)
    c.polygon(q([(-0.05, 0.42), (0.05, 0.42), (0.05, 0.34), (-0.05, 0.34)]), fill=CASE, color="ink", width=0.8 * k)
    c.polygon(q([(-0.40, 0.47), (0.40, 0.47), (0.33, 0.42), (-0.33, 0.42)]), fill=GLASS, color="ink", width=0.9 * k)
    if weight:
        brass(c, x, y + 0.47 * s, s, k)
    glass = q([(-0.20, 0.115), (0.20, 0.295)])
    c.rounded_rect(*glass[0], *glass[1], 0.02, fill="white", color="ink", width=0.7 * k)
    return glass


def brass(c, x, y, s=1.0, k=1.0):
    """A brass weight that stands at (x, y)."""
    q = put(x, y, s)
    c.polygon(q([(-0.045, 0.24), (0.045, 0.24), (0.05, 0.32), (-0.05, 0.32)]), fill=BRASS, color="ink", width=0.8 * k)
    c.polygon(q(sh.blob(0.085, 0.045, 0.0, n=30) + (0, 0.345)), fill=BRASS, color="ink", width=0.8 * k)
    c.rounded_rect(*q([(-0.155, 0.0)])[0], *q([(0.155, 0.25)])[0], 0.03 * s, fill=BRASS, color="ink", width=0.9 * k)
    c.segment(q([(-0.105, 0.045)])[0], q([(-0.105, 0.205)])[0], color="white", width=1.3 * k)


def sheet(c, x, y, wide, tall, rows=(), k=1.0):
    """A sheet of paper with a folded corner; (x, y) is its lower left corner. rows are pairs: steps in, and length."""
    f = 0.20 * wide
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall - f), (x + wide - f, y + tall), (x, y + tall)], fill="white", color="ink", width=1.0 * k)
    c.polygon([(x + wide - f, y + tall), (x + wide - f, y + tall - f), (x + wide, y + tall - f)], fill=CASE, color="ink", width=0.8 * k)
    step = (tall - 1.7 * f) / max(len(rows), 1)
    for i, (inset, long) in enumerate(rows):
        x0, yy = x + wide * (0.13 + 0.12 * inset), y + tall - 1.4 * f - i * step
        c.path([(x0, yy), (x0 + wide * long, yy)], color="muted", width=1.4 * k)


def pencil(c, x, y, long, angle=0.0, k=1.0, wide=0.09):
    """A pencil with its tip at (x, y); the angle is the direction from the tip to its end."""
    q = put(x, y, 1.0, angle)
    h = wide / 2
    c.polygon(q([(0, 0), (0.15, h), (0.15, -h)]), fill="white", color="ink", width=0.8 * k)
    c.polygon(q([(0, 0), (0.055, h * 0.37), (0.055, -h * 0.37)]), fill="ink", color="ink", width=0.5 * k)
    c.polygon(q([(0.15, h), (long - 0.09, h), (long - 0.09, -h), (0.15, -h)]), fill=BRASS, color="ink", width=0.8 * k)
    c.segment(q([(0.15, 0.0)])[0], q([(long - 0.09, 0.0)])[0], color="ink", width=0.4 * k)
    c.polygon(q([(long - 0.09, h), (long, h), (long, -h), (long - 0.09, -h)]), fill=CASE, color="ink", width=0.8 * k)


def moth(c, x, y, s, angle=0.0, k=1.0):
    """A moth from above, s from wing tip to wing tip, with its middle at (x, y)."""
    for m in (False, True):
        q = put(x, y, s, angle, m)
        hind = sh.spline([(0.03, 0.02), (0.20, 0.02), (0.36, -0.08), (0.33, -0.24), (0.17, -0.27), (0.05, -0.15)], 8, closed=True)
        c.polygon(q(hind), fill=tint("membrane", 0.75), color="ink", width=0.7 * k)
        c.path(q(sh.spline([(0.33, -0.17), (0.19, -0.20), (0.08, -0.13)], 8)), color=tint("membrane", 0.3), width=0.8 * k)
        fore = sh.spline([(0.02, 0.13), (0.22, 0.22), (0.42, 0.25), (0.50, 0.21), (0.43, 0.06), (0.30, -0.04), (0.14, -0.02), (0.03, 0.02)], 8, closed=True)
        c.polygon(q(fore), fill=tint("membrane", 0.45), color="ink", width=0.8 * k)
        for f in (0.35, 0.72):
            top, low = np.array([(0.05, 0.14), (0.48, 0.235)]), np.array([(0.05, 0.02), (0.42, 0.04)])
            a, b = top[0] * (1 - f) + top[1] * f, low[0] * (1 - f) + low[1] * f
            zig = [a, a * 0.66 + b * 0.34 + (0.02, 0), a * 0.34 + b * 0.66 - (0.012, 0), b]
            c.path(q(sh.spline(zig, 6)), color=tint("ink", 0.25), width=0.7 * k)
        c.circle(q([(0.26, 0.115)])[0], 0.022 * s, fill="white", color="ink", width=0.5 * k)
        c.path(q(sh.spline([(0.02, 0.19), (0.07, 0.27), (0.15, 0.32)], 8)), color="ink", width=0.7 * k)
    q = put(x, y, s, angle)
    c.polygon(q(sh.blob(0.042, 0.17, 0.0, n=36) + (0, -0.09)), fill=tint("membrane", 0.62), color="ink", width=0.7 * k)
    for v in (-0.20, -0.15, -0.10, -0.05):
        c.segment(q([(-0.034, v)])[0], q([(0.034, v)])[0], color="ink", width=0.4 * k)
    c.polygon(q(sh.blob(0.058, 0.075, 0.0, n=30) + (0, 0.08)), fill=tint("membrane", 0.25), color="ink", width=0.7 * k)
    c.circle(q([(0, 0.175)])[0], 0.034 * s, fill=tint("membrane", 0.25), color="ink", width=0.7 * k)


def glass(c, x, y, r, angle=-45.0, k=1.0, fill="white"):
    """The lens of a magnifying glass and its handle. Draw what it shows after it, and then the rim."""
    q = put(x, y, r, angle)
    c.polygon(q([(1.0, -0.09), (1.28, -0.09), (1.28, 0.09), (1.0, 0.09)]), fill=CASE, color="ink", width=0.8 * k)
    c.polygon(q([(1.25, -0.16), (2.15, -0.16), (2.24, -0.07), (2.24, 0.07), (2.15, 0.16), (1.25, 0.16)]), fill=tint("ink", 0.35), color="ink", width=0.8 * k)
    if fill:
        c.circle((x, y), r, fill=fill, color="ink", width=1.0)
    rim(c, x, y, r, k)


def rim(c, x, y, r, k=1.0):
    c.circle((x, y), r, color="ink", width=3.0 * k)
    c.circle((x, y), r, color=CASE, width=1.3 * k)


def maize(c, x, y, h, k=1.0, leaves=6, soil=True):
    """A young maize plant, h high, that stands at (x, y): leaves by turns on two sides, each with a pale midrib."""
    q = put(x, y, h)
    plan = [(0.10, -1, 0.26, 0.12), (0.18, 1, 0.34, 0.20), (0.27, -1, 0.42, 0.27), (0.36, 1, 0.42, 0.33), (0.46, -1, 0.36, 0.36), (0.54, 1, 0.27, 0.36)][:leaves]
    if soil:
        t = np.linspace(-1, 1, 30)
        c.polygon(q(np.vstack([np.stack([0.26 * t, 0.035 * (1 - t**2)], 1), [(0.20, -0.05), (-0.20, -0.05)]])), fill=tint("membrane", 0.55), color="membrane", width=0.6 * k)
    top = sh.spline([(0.0, 0.54), (0.01, 0.74), (0.05, 0.90), (0.12, 1.0)], 10)
    c.polygon(q(sh.tube(top, np.interp(np.linspace(0, 1, len(top)), [0, 0.45, 1], [0.030, 0.060, 0.004]))), fill=LEAF, color="plastid", width=0.7 * k)
    c.path(q(top[2:-4]), color="white", width=0.8 * k)
    c.polygon(q(sh.tube(sh.spline([(0, 0.0), (0.004, 0.3), (0, 0.60)], 8), np.linspace(0.060, 0.030, 17))), fill=tint("plastid", 0.72), color="plastid", width=0.7 * k)
    for v, side, long, up in plan:
        line = sh.spline([(0.0, v), (0.22 * long, v + 0.52 * up), (0.62 * long, v + 0.74 * up), (long, v + 0.36 * up)], 12) * (side, 1)
        u = np.linspace(0, 1, len(line))
        wide = np.interp(u, [0, 0.12, 0.45, 0.8, 1], [0.042, 0.052, 0.072, 0.046, 0.003])
        c.polygon(q(sh.tube(line, wide)), fill=LEAF, color="plastid", width=0.7 * k)
        c.path(q(line[2:-5]), color="white", width=0.8 * k)
        c.path(q([(-0.030 * side, v + 0.012), (0.030 * side, v - 0.004)]), color="plastid", width=0.6 * k)


def cell(c, x, y, r, k=1.0, bud=False):
    """A yeast cell as you see it under a small microscope: an outline and a bright vacuole."""
    if bud:
        c.polygon(sh.place(sh.blob(0.55, 0.60, 0.0, n=26), (x + 1.02 * r, y + 0.95 * r), 0, r), fill=tint("wall", 0.55), color="ink", width=0.7 * k)
    c.polygon(sh.place(sh.blob(1.0, 1.12, 0.0, n=32), (x, y), -40, r), fill=tint("wall", 0.55), color="ink", width=0.8 * k)
    c.polygon(sh.place(sh.blob(0.42, 0.40, 0.0, n=22), (x - 0.18 * r, y - 0.16 * r), 0, r), fill="white", color="wall", width=0.5 * k)


def small_fish(c, x, y, long, mirror=False, k=1.0, fill=None):
    """A river fish from the side with its middle at (x, y); it looks to the right."""
    q = put(x, y, long, 0, mirror)
    fill = fill or tint("water", 0.45)
    c.polygon(q([(-0.36, 0.03), (-0.52, 0.16), (-0.47, 0.0), (-0.52, -0.16), (-0.36, -0.03)]), fill=fill, color="ink", width=0.7 * k)
    c.polygon(q([(-0.06, 0.13), (-0.02, 0.23), (0.13, 0.14)]), fill=fill, color="ink", width=0.7 * k)
    c.polygon(q([(-0.16, -0.10), (-0.18, -0.20), (-0.04, -0.13)]), fill=fill, color="ink", width=0.7 * k)
    body = sh.spline([(0.50, 0.01), (0.36, 0.10), (0.10, 0.155), (-0.16, 0.11), (-0.38, 0.035), (-0.38, -0.035), (-0.16, -0.11), (0.10, -0.15), (0.36, -0.10)], 8, closed=True)
    c.polygon(q(body), fill=fill, color="ink", width=0.9 * k)
    c.path(q(sh.spline([(0.29, 0.115), (0.245, 0.0), (0.29, -0.115)], 8)), color="ink", width=0.6 * k)
    c.path(q(sh.spline([(0.22, 0.02), (0.0, 0.03), (-0.34, 0.0)], 8)), color="ink", width=0.45 * k)
    c.circle(q([(0.375, 0.035)])[0], 0.024 * long, fill="white", color="ink", width=0.5 * k)
    c.stipple(q([(0.38, 0.035)]), 0.012 * long, color="ink", layer=MAIN)
