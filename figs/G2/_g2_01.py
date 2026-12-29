"""Helpers of the figures of G2, Chapter 1, "What genes are made of". One unit of a drawing is one inch on the page.

DNA is blue, RNA orange and protein plum, as in the whole kit. A living cell has a full outline, a dead one a broken outline."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
CELL = tint("wall", 0.62)
COAT = tint("wall", 0.90)
WATER = tint("water", 0.86)
PROT = tint("protein", 0.72)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c, wide, high):
    c.view(0, wide, 0, high)
    c.scale_for = lambda *a: (2.54, 2.54)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.0, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.5)


def oval(x, y, a, b=0.0, n=48, angle=0.0, power=2.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n, power=power), (x, y), angle)


def put(x, y, s, angle=0.0):
    """A function that places points of a drawing of the size 1 at (x, y) with the size s."""
    return lambda pts: sh.place(pts, (x, y), angle, s)


# ------------------------------------------------------------------------------------------------ bacteria
def pair(c, x, y, s, smooth=True, dead=False, angle=0.0):
    """A pair of round bacteria, s long. A smooth pair has a wide coat; a dead one has a broken outline."""
    dash = "densely dashed" if dead else "solid"
    if smooth:
        c.path(oval(x, y, 0.78 * s, 0.54 * s, angle=angle, power=2.3), closed=True, color=GREY if dead else "wall", width=0.7, fill="white" if dead else COAT, dash=dash)
    q = put(x, y, s, angle)
    for m in (-1, 1):
        body = np.array(oval(0, 0, 0.235, 0.215)) + [m * 0.235, 0]
        c.path(q(body), closed=True, color=GREY if dead else "ink", width=0.8, fill="white" if dead else CELL, dash=dash)


def rod_cell(c, x, y, long, wide, fill=CELL, width=1.0):
    c.path(sh.capsule(long, wide, 80) + np.array([x, y]), closed=True, fill=fill, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ glass
def tube(c, x, y, wide, high, level, fill=WATER, tip="round"):
    """A tube of glass with its lower end at (x, y), filled up to the share `level`."""
    r = wide / 2
    if tip == "round":
        t = np.linspace(math.pi, 2 * math.pi, 24)
        low = np.stack([x + r * np.cos(t), y + r + r * np.sin(t)], axis=1)
    else:
        low = np.array([(x - r, y + 0.42 * high), (x - 0.22 * r, y + 0.02), (x, y), (x + 0.22 * r, y + 0.02), (x + r, y + 0.42 * high)])
    top = y + level * high
    c.path(np.vstack([[(x - r, top)], low, [(x + r, top)]]), closed=True, fill=fill, color=None)
    c.path([(x - r, top), (x + r, top)], color="water", width=0.7)
    c.path(np.vstack([[(x - r - 0.03, y + high), (x - r, y + high - 0.02)], low, [(x + r, y + high - 0.02), (x + r + 0.03, y + high)]]), color="ink", width=1.0)
    return low


def thread(c, pts, width=2.0, edge=GREY, fill="white"):
    """A white thread with a thin grey edge."""
    c.spline(pts, color=edge, width=width + 0.9, cap="round")
    c.spline(pts, color=fill, width=width, cap="round")


def tangle(c, x, y, a, b, seed=0, n=5, width=1.6):
    """A few loose white threads in a room with the half axes a and b."""
    rs = sh.rng("tangle", seed)
    for k in range(n):
        t = np.linspace(0, 1, 7)
        u = rs.uniform(0, 2 * math.pi)
        r = 0.35 + 0.65 * np.sin(math.pi * t + rs.uniform(0, 1.0)) ** 2
        ang = u + t * rs.uniform(2.6, 5.0) * rs.choice([-1, 1])
        thread(c, np.stack([x + a * r * np.cos(ang), y + b * r * np.sin(ang)], axis=1), width)


# ------------------------------------------------------------------------------------------------ the phage
def head_shape(s=1.0):
    """The six-sided head of a T-even phage: 1.0 long and 0.72 wide, with its lower corner at the origin."""
    return np.array([(0, 0), (0.36, 0.20), (0.36, 0.80), (0, 1.0), (-0.36, 0.80), (-0.36, 0.20)]) * s


def packed(s, inset=0.075, rows=9):
    """The thread of DNA folded to and fro in the head."""
    pts = []
    lo, hi = 0.13, 0.87
    for k, y in enumerate(np.linspace(lo, hi, rows)):
        half = 0.36 * min(1, (y + 0.02) / 0.20, (1.02 - y) / 0.20) - inset
        half = max(half, 0.03)
        a, b = (-half, half) if k % 2 == 0 else (half, -half)
        pts += [(a * 0.96, y), (0, y + 0.012 * (-1) ** k), (b * 0.96, y)]
    return np.array(pts) * s


def phage(c, x, y, s, angle=0.0, full=True, color="protein", fill=PROT, width=0.8, legs=True, dna="dna", dna_width=1.0, spread=1.0):
    """A small phage. (x, y) is the plate at the end of its tail, s the length of its head; the head is up."""
    q = put(x, y, s, angle)
    if legs:
        for m in (-1, 1):
            for a, b in ((0.40, 0.62), (0.22, 0.40)):
                c.path(q([(m * 0.06, 0.05), (m * a * spread, 0.36), (m * b * spread, 0.0)]), color=color, width=width * 0.8)
    c.path(q([(-0.075, 0.03), (0.075, 0.03), (0.075, 0.84), (-0.075, 0.84)]), closed=True, fill=fill, color=color, width=width)
    c.path(q([(-0.14, 0.0), (0.14, 0.0), (0.12, 0.07), (-0.12, 0.07)]), closed=True, fill=color, color=color, width=width * 0.6)
    c.path(q(head_shape() + [0, 0.82]), closed=True, fill=fill if full else "white", color=color, width=width * 1.5)
    if full:
        c.spline(q(packed(1.0, 0.09, 6) + [0, 0.82]), color=dna, width=dna_width, cap="round")


def coat(c, x, y, s, angle=0.0, width=0.8):
    """An empty coat that floats, with its middle at (x, y)."""
    a = math.radians(angle)
    phage(c, x + 0.9 * s * math.sin(a), y - 0.9 * s * math.cos(a), s, angle=angle, full=False, legs=False, width=width)


# ------------------------------------------------------------------------------------------------ the rod-shaped virus
def helix(x0, x1, y, amp, pitch, n=20):
    m = max(int((x1 - x0) / pitch * n), 8)
    x = np.linspace(x0, x1, m)
    return np.stack([x, y + amp * np.sin(2 * math.pi * (x - x0) / pitch)], axis=1)


def rod(c, x, y, long, high=0.24, dotted=False, rna="rna", bare=0.30, coat=True):
    """A piece of a tobacco mosaic virus from x on, with its bare RNA at the left end. dotted marks the other coat."""
    if coat:
        c.rounded_rect(x, y - high / 2, x + long, y + high / 2, 0.05, fill=PROT if dotted else "white", color="protein", width=1.0)
        step = 0.115
        k = 1
        while x + k * step < x + long - 0.04:
            u = x + k * step
            c.path([(u + 0.015, y - high / 2), (u - 0.015, y + high / 2)], color="protein", width=0.5)
            k += 1
        if dotted:
            for j in range(k):
                for v in (-0.26, 0.26):
                    u = x + (j + 0.5) * step
                    if u < x + long - 0.05:
                        c.circle((u, y + v * high), 0.021, fill="protein", color=None)
    if rna:
        c.spline(helix(x - bare, x + (0.0 if coat else long), y, high * 0.34, 0.15), color=rna, width=1.5, cap="round")


def leaf(c, x, y, s, spots=True, angle=0.0):
    """A leaf with light patches, s long, with its middle at (x, y)."""
    q = put(x, y, s, angle)
    up = sh.spline([(-0.5, 0), (-0.32, 0.20), (0.0, 0.27), (0.30, 0.16), (0.5, 0.0)], 10)
    c.path(q(np.vstack([up, (up * [1, -1])[::-1][1:-1]])), closed=True, fill=tint("plastid", 0.55), color="plastid", width=1.0)
    if spots:
        for u, v, a, b in ((-0.22, 0.09, 0.07, 0.045), (0.06, 0.14, 0.08, 0.05), (0.26, 0.05, 0.06, 0.035), (-0.05, -0.10, 0.09, 0.05), (0.20, -0.09, 0.06, 0.035), (-0.28, -0.07, 0.05, 0.03)):
            c.path(q(oval(u, v, a, b, 20)), closed=True, fill=tint("wall", 0.80), color=None)
    c.path(q([(-0.66, 0), (0.46, 0)]), color="plastid", width=1.1)
    for u in (-0.30, -0.10, 0.10, 0.28):
        for m in (-1, 1):
            c.path(q([(u, 0), (u + 0.09, m * 0.17 * (1 - abs(u)))]), color="plastid", width=0.6)


def double(c, x0, x1, y, amp=0.05, pitch=0.30, width=1.4, path=None):
    """A thread of DNA as two strands that wind round each other to the right, in two shades of blue."""
    n = int((x1 - x0) / pitch * 24)
    x = np.linspace(x0, x1, n)
    t = 2 * math.pi * (x - x0) / pitch
    one = np.stack([x, y + amp * np.cos(t)], axis=1)
    two = np.stack([x, y + amp * np.cos(t + 2.4)], axis=1)
    pale = tint("dna", 0.45)
    c.spline(two, color=pale, width=width, cap="round")
    c.spline(one, color="dna", width=width, cap="round")
    # the parts of the second strand that lie in front: sin(t + 2.4) > 0
    f = np.sin(t + 2.4) > 0
    run = []
    for k in range(n):
        if f[k]:
            run.append(two[k])
        if (not f[k] or k == n - 1) and run:
            if len(run) > 4:
                c.spline(np.array(run), color="white", width=width + 1.1)
                c.spline(np.array(run), color=pale, width=width, cap="round")
            run = []


def curve_band(pts, wide):
    """The outline of a finger or a cord along a smooth line."""
    return sh.tube(sh.resample(sh.spline(np.array(pts), 16), n=40), wide)
