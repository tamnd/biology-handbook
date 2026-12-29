"""Helpers shared by the figures of P1, Chapter 2, "Walls, plastids and a large vacuole". One unit of a drawing is one inch on the page,
unless a program says that it is one micrometre."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREEN = "plastid"  # the leaf green of the volume
WALL = tint("wall", 0.35)
EDGE = tint("wall", 0.05)
SAP = tint("water", 0.80)  # the vacuole
WATER = tint("water", 0.86)  # water in a glass
PLASM = tint("wall", 0.90)  # cytoplasm
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
RED = "#C8452F"  # the red of a ripe tomato


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, turn=0.0, n=90):
    p = sh.blob(a, b or a, rough=0, n=n)
    t = math.radians(turn)
    return p @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]) + np.array([x, y])


def curve(pts, n=160):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(pts, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


# ------------------------------------------------------------------------------------------------ whole things
def lettuce(c, spine, wide, fill=None, limp=False, veins=7, edge=None, tuck=1.0):
    """A leaf of a loose lettuce along its midrib, from the base to the tip: narrow and pale below, broad with a wavy edge above.
    tuck < 1 makes the blade narrower on the right-hand side in the middle part, where the midrib bends round it."""
    fill = fill or tint(GREEN, 0.62)
    edge = edge or tint(GREEN, 0.05)
    n = 240
    p = curve(spine, n)
    nr = sh.normals(p)
    t = np.linspace(0, 1, n)
    prof = np.interp(t, [0, 0.10, 0.30, 0.55, 0.78, 0.92, 1.0], [0.16, 0.20, 0.55, 0.95, 1.0, 0.66, 0.02])
    prof = np.convolve(np.pad(prof, 12, mode="edge"), np.ones(25) / 25, mode="valid")
    prof[-1] = 0.0
    sides, half, fold = [], {}, {}
    for m, ph in ((1, 0.0), (-1, 1.3)):
        a = np.clip((t - 0.22) / 0.2, 0, 1) * np.clip((1.02 - t) / 0.12, 0, 1)
        wave = 1 + a * ((0.045 if limp else 0.085) * np.sin(44 * t + ph) + 0.03 * np.sin(97 * t + 2 * ph))
        side = prof * (1 if m > 0 else 1 - (1 - tuck) * np.exp(-(((t - 0.54) / 0.22) ** 2)))
        half[m] = side
        q = p + m * nr * (wide / 2 * side * wave)[:, None]
        near = np.min(np.hypot(q[:, None, 0] - p[None, :, 0], q[:, None, 1] - p[None, :, 1]), axis=1)
        fold[m] = near < 0.90 * wide / 2 * side * wave  # where the blade would cross itself at the inner side of the bend
        q = q[~fold[m]]
        sides.append(q)
    out = np.vstack([sides[0], sides[1][::-1]])
    c.polygon(out, fill=fill, color=edge, width=1.0)
    for k in range(veins):
        i = int(n * (0.24 + 0.085 * k))
        for m in (1, -1):
            if fold[m][i : i + 40].any():
                continue
            j = min(n - 1, i + int(n * 0.13))
            e = p[j] + m * nr[j] * wide / 2 * half[m][j] * 0.80
            mid = p[(i + j) // 2] + m * nr[(i + j) // 2] * wide / 2 * half[m][(i + j) // 2] * 0.32
            c.spline([p[i], mid, e], color=tint("wall", 0.72), width=0.9, cap="round")
    v = wide * np.interp(t, [0, 0.12, 0.5, 0.9, 1], [0.155, 0.15, 0.085, 0.03, 0.01])
    c.polygon(sh.tube(p[: int(0.94 * n)], v[: int(0.94 * n)]), fill=tint("wall", 0.88), color=tint("wall", 0.45), width=0.5)
    return p


def leaf(c, spine, wide, fill=None):
    """A plain leaf blade along its midrib, for small pictures."""
    p = curve(spine, 80)
    t = np.linspace(0, 1, 80)
    v = wide * np.sin(math.pi * np.clip(t, 0.0, 1) ** 0.8) ** 0.8
    v[t < 0.02] = 0.01
    c.polygon(sh.tube(p, np.maximum(v, 0.006)), fill=fill or tint(GREEN, 0.45), color=tint(GREEN, 0.0), width=0.9)
    c.path(p, color=tint(GREEN, 0.0), width=0.7)


# ------------------------------------------------------------------------------------------------ cells and plastids
def box(x0, y0, x1, y1, r=0.06, slack=0.0, waves=5, n=30):
    """The outline of a cell. slack is how far the sides fall in and out in waves."""
    rs = []
    for (ax, ay), (bx, by) in (((x0 + r, y0), (x1 - r, y0)), ((x1, y0 + r), (x1, y1 - r)), ((x1 - r, y1), (x0 + r, y1)), ((x0, y1 - r), (x0, y0 + r))):
        a, b = np.array([ax, ay]), np.array([bx, by])
        s = np.linspace(0, 1, n)[:, None]
        q = a + (b - a) * s
        if slack:
            d = (b - a) / np.hypot(*(b - a))
            o = np.array([-d[1], d[0]])
            k = max(1, round(waves * np.hypot(*(b - a)) / 0.6))
            q = q + o * slack * (np.sin(math.pi * s) * 0.8 + 0.5 * np.sin(math.pi * s) * np.sin(2 * math.pi * k * s))
        rs.append(q)
        t = np.arctan2(b[1] - a[1], b[0] - a[0]) - math.pi / 2 + np.linspace(0, math.pi / 2, 9)[1:-1]
        mid = b + r * np.array([a[1] - b[1], b[0] - a[0]]) / np.hypot(*(b - a))
        rs.append(np.stack([mid[0] + r * np.cos(t), mid[1] + r * np.sin(t)], axis=1))
    return np.vstack(rs)


def cell(c, x0, y0, x1, y1, wall=2.2, slack=0.0, coat=0.05, sap=True, r=0.08):
    """A plant cell cut open: wall, cytoplasm and one vacuole."""
    o = box(x0, y0, x1, y1, r, slack)
    c.polygon(o, fill=PLASM, color=EDGE, width=wall)
    if sap:
        c.polygon(box(x0 + coat, y0 + coat, x1 - coat, y1 - coat, r * 0.9, slack), fill=SAP, color=tint("water", 0.35), width=0.7)
    return o


def chloro(c, x, y, a, turn=0.0, fill=None, stacks=0):
    """A chloroplast from the side, 2a long; stacks > 0 draws piles of green membranes in it."""
    b = 0.52 * a
    c.polygon(oval(x, y, a, b, turn), fill=fill or tint(GREEN, 0.35), color=tint(GREEN, 0.0), width=0.8)
    t = math.radians(turn)
    m = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
    for k in range(stacks):
        u = (-0.55 + 1.1 * k / max(1, stacks - 1)) * a
        h = 0.30 * a * (1 - 0.35 * abs(u) / a)
        for j in range(5):
            v = -h + 2 * h * j / 4
            q = np.array([[u - 0.13 * a, v], [u + 0.13 * a, v]]) @ m + np.array([x, y])
            c.segment(q[0], q[1], color=tint(GREEN, 0.0), width=1.7)


def nucleus(c, x, y, a, b=0.0):
    c.polygon(oval(x, y, a, b or a), fill=tint("ink", 0.70), color="ink", width=0.7)
    c.circle((x + 0.2 * a, y + 0.1 * a), 0.28 * a, fill="ink", color=None)


def glass(c, x, y, wide, high, water, front=None):
    """A drinking glass with its middle at x and its foot at y. Returns the two upper corners."""
    t, b = wide / 2, wide / 2 * 0.80
    k = lambda h: b + (t - b) * h / high  # noqa: E731
    c.polygon([(x - k(0.05), y + 0.05), (x + k(0.05), y + 0.05), (x + k(water), y + water), (x - k(water), y + water)], fill=WATER, color=None)
    c.segment((x - k(water), y + water), (x + k(water), y + water), color=tint("water", 0.25), width=1.0)
    if front:
        front()
    c.path([(x - t, y + high), (x - b, y), (x + b, y), (x + t, y + high)], color=GREY, width=1.5)
    c.segment((x - k(0.05), y + 0.05), (x + k(0.05), y + 0.05), color=GREY, width=0.8)
    return (x - t, y + high), (x + t, y + high)
