"""Helpers shared by the figures of A2, Chapter 11, "Lymph and defence in outline". One unit of a drawing is one inch on the page.

In every figure of the chapter green is lymph, dark red is blood, the pale blue cells with a blue nucleus are white cells, and the rust-coloured rods and balls are bacteria."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LYMPH = tint("wall", 0.55)
FLUID = tint("wall", 0.84)          # fluid between the cells
BLOOD = tint("energy", 0.38)
WALL = tint("membrane", 0.70)       # the wall of a vessel
CELL = tint("dna", 0.84)            # a white cell
NUCLEUS = tint("dna", 0.40)
TISSUE = tint("membrane", 0.88)
MUCUS = tint("wall", 0.72)
SKIN = tint("membrane", 0.90)
GERM = tint("accent", 0.30)
PALE = tint("muted", 0.82)
CLEAR = tint("water", 0.86)
GLAND = tint("signal", 0.72)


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


def oval(x, y, a, b=0.0, angle=0.0, n=48):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def closed(pts, n=10):
    return sh.spline(pts, n, closed=True)


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


# --- bacteria ---------------------------------------------------------------------------------------------------------
def rod(c, x, y, long, angle=0.0, wide=0.0, fill=GERM):
    """A rod-shaped bacterium."""
    c.polygon(sh.place(sh.capsule(long, wide or 0.38 * long), (x, y), angle), fill=fill, color="accent", width=0.9)


def broken(c, x, y, long, angle=0.0):
    """A rod that has fallen into pieces."""
    v = 0.36 * long
    for u, d, a in ((-0.36, 0.05, 12), (0.02, -0.07, -20), (0.38, 0.06, 25)):
        p = sh.place([(u * long, d * long)], (x, y), angle)[0]
        c.polygon(sh.place(sh.blob(0.15 * long, v / 2, rough=0.22, rs=sh.rng("broken", round(u, 2)), n=20), p, angle + a), fill=GERM, color="accent", width=0.8)


def ball(c, x, y, r):
    """A round bacterium."""
    c.circle((x, y), r, fill=GERM, color="accent", width=0.9, n=30)


# --- white cells ------------------------------------------------------------------------------------------------------
def lobes(c, x, y, r, angle=0.0):
    """The nucleus of a neutrophil: three lobes on a thread."""
    pts = sh.place([(-0.42 * r, -0.10 * r), (-0.02 * r, 0.22 * r), (0.40 * r, -0.08 * r)], (x, y), angle)
    c.path(pts, color="dna", width=1.4)
    for p in pts:
        c.polygon(oval(*p, 0.23 * r, 0.20 * r, angle, 24), fill=NUCLEUS, color="dna", width=0.7)


def white(c, x, y, r, angle=0.0, seed=1, nucleus=True):
    """A round white cell with the nucleus of a neutrophil."""
    c.polygon(sh.place(sh.blob(r, r, rough=0.03, rs=sh.rng("white", seed), n=40), (x, y), angle), fill=CELL, color="ink", width=0.9)
    if nucleus:
        lobes(c, x, y, r, angle)


def small(c, x, y, r, fill=CELL):
    """A small round cell with a large nucleus: a lymphocyte."""
    c.circle((x, y), r, fill=fill, color="ink", width=0.6, n=24)
    c.circle((x, y), 0.68 * r, fill=NUCLEUS, color=None, n=24)


# --- vessels ----------------------------------------------------------------------------------------------------------
def flaps(c, x, y, half, angle=90.0, open=True, width=1.6):
    """The two flaps of a valve that points in the direction of the angle. half is half the width of the vessel."""
    for s in (1, -1):
        tip = 0.46 if open else 0.02
        q = sh.place([(0.0, s * half), (0.55 * half, s * half * (0.80 if open else 0.62)), (1.25 * half, s * half * tip)], (x, y), angle)
        c.spline(list(q), color="ink", width=width, cap="round")


def vessel(c, pts, wide, fill=LYMPH, valves=(), width=0.9, open=True, n=14):
    """A vessel along the points with open ends. valves are places along it, from 0 to 1. wide may be an array for each point."""
    p = sh.spline(pts, n)
    u = np.atleast_1d(np.asarray(wide, float))
    u = sh.spline(np.stack([np.linspace(0, 1, len(u)), u], 1), 12)[:, 1] if len(u) > 1 else u
    v = np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(u)), u) / 2
    nr = sh.normals(p) * v[:, None]
    c.polygon(np.vstack([p + nr, (p - nr)[::-1]]), fill=fill, color=None)
    for q in (p + nr, p - nr):
        c.path(q, color="ink", width=width)
    t = sh.tangents(p)
    for k in valves:
        i = int(k * (len(p) - 1))
        flaps(c, *p[i], v[i], math.degrees(math.atan2(t[i][1], t[i][0])), open, width=width + 0.4)
    return p


# --- the larva of a starfish -------------------------------------------------------------------------------------------
def larva(s=1.0, grain=0.018):
    """The outline of a clear larva, about 2 s high, its mouth to the front: an egg-shaped body with five pairs of soft wavy arms."""
    parts = [sh.blob(0.50, 0.74, rough=0, n=60)]
    arms = [[(0.10, 0.60), (0.16, 0.86), (0.10, 1.08)], [(0.28, 0.50), (0.52, 0.72), (0.56, 0.98)], [(0.36, 0.18), (0.68, 0.28), (0.84, 0.52)],
            [(0.36, -0.16), (0.68, -0.18), (0.90, 0.02)], [(0.28, -0.48), (0.54, -0.62), (0.80, -0.50)]]
    for a in arms:
        for m in (1, -1):
            q = sh.spline(np.asarray(a) * [m, 1], 8)
            parts.append(sh.tube(q, np.linspace(0.20, 0.10, len(q))))
    return sh.union(parts, grain, 2.0, n=120) * s


def draw_larva(c, x, y, s, angle=0.0, gut=True, width=1.0):
    c.spline(list(sh.place(larva(s), (x, y), angle)), closed=True, fill=CLEAR, color="water", width=width)
    if gut:
        for q in ([(0.0, 0.44), (0.13, 0.36), (0.07, 0.14), (0.0, 0.10), (-0.07, 0.14), (-0.13, 0.36)], [(0.0, 0.08), (0.16, -0.02), (0.18, -0.24), (0.0, -0.38), (-0.18, -0.24), (-0.16, -0.02)]):
            c.polygon(sh.place(closed(q), (x, y), angle, s), fill=tint("rna", 0.70), color="rna", width=0.8 * width)
        c.spline(list(sh.place([(0.02, -0.38), (0.12, -0.52), (0.02, -0.62)], (x, y), angle, s)), color="rna", width=2.4 * width, cap="round")


def loose(c, x, y, r, seed):
    """A loose cell of a larva, with short uneven arms."""
    rs = sh.rng("loose", seed)
    c.polygon(sh.place(sh.blob(r, r, rough=0.34, rs=rs, n=30, modes=(3, 6)), (x, y), float(rs.rand() * 360)), fill=tint("dna", 0.60), color="dna", width=0.7)
    c.circle((x, y), 0.34 * r, fill="dna", color=None, n=14)


def thorn(c, x, y, long, angle, wide=0.0):
    """A rose thorn with its tip at (x, y). The angle is the direction from the tip to the base."""
    v = wide or 0.30 * long
    q = np.vstack([sh.spline([(0, 0), (0.45 * long, 0.13 * v), (long, 0.55 * v)], 8), sh.spline([(long, -0.45 * v), (0.45 * long, -0.20 * v), (0, 0)], 8)])
    c.polygon(sh.place(q, (x, y), angle), fill=tint("membrane", 0.35), color="membrane", width=1.0)
