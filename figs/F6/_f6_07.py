"""Helpers shared by the figures of F6, Chapter 7, "Files and tables". One unit of a drawing is one inch on the page.

A table is a grid of cells; a cell that holds NA, or nothing, stands on a tint. The three penguins have the signs of the
volume: Adelie a circle, Chinstrap a square, Gentoo a triangle.
"""

import csv
import os
import re

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

RAW = os.path.join(os.path.dirname(__file__), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "penguins", "extract", "penguins-raw.csv")
HOLE = tint("ink", 0.80)
GLASS = tint("ink", 0.94)
STONE = tint("ink", 0.72)
HEAD = tint("ink", 0.88)
LEAF = tint("plastid", 0.55)
CLAY = tint("rna", 0.55)
SOIL = tint("ink", 0.35)
FEET = tint("rna", 0.35)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def code(c, x, y, words, pos="center", color="ink"):
    """Words of a file or a program, in letters of one width; the braces keep the point of a number in Vietnamese."""
    words = re.sub(r"(?<=\d)([.,])(?=\d)", r"\1{}", words)
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0, mirror=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def oval(x, y, a, b, n=30):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def rows():
    """The 344 rows of the raw table, each a dict with the names of the header."""
    with open(RAW, encoding="utf8", newline="") as f:
        out = list(csv.DictReader(f))
    assert len(out) == 344 and len(out[0]) == 17
    return out


# ------------------------------------------------------------------------------------------------ paper and tables
def sheet(c, x, y, wide, tall, lines=0, k=1.0, fold=0.13, long=(0.72, 0.60, 0.74, 0.50, 0.66)):
    """A sheet of paper with a folded corner; (x, y) is its lower left corner."""
    f = min(fold, 0.25 * wide)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall - f), (x + wide - f, y + tall), (x, y + tall)], fill="white", color="ink", width=1.0 * k)
    c.polygon([(x + wide - f, y + tall), (x + wide - f, y + tall - f), (x + wide, y + tall - f)], fill=STONE, color="ink", width=0.8 * k)
    for i in range(lines):
        v = y + tall - 1.35 * f - (i + 0.3) * (tall - 1.7 * f) / lines
        c.segment((x + 0.12 * wide, v), (x + (0.12 + long[i % len(long)]) * wide, v), color="muted", width=1.2 * k)


def cells(c, x, y, widths, high, table, header=True, tinted=(), red=(), k=1.0, headmono=False):
    """A table with its upper left corner at (x, y). tinted and red hold (row, column) of cells, from 0 with the header."""
    wide, n = sum(widths), len(table)
    if header:
        c.polygon([(x, y - high), (x + wide, y - high), (x + wide, y), (x, y)], fill=HEAD, color=None)
    lefts = [x + sum(widths[:j]) for j in range(len(widths) + 1)]
    for i, j in tinted:
        c.polygon([(lefts[j], y - (i + 1) * high), (lefts[j + 1], y - (i + 1) * high), (lefts[j + 1], y - i * high), (lefts[j], y - i * high)], fill=HOLE, color=None)
    for i in range(n + 1):
        c.segment((x, y - i * high), (x + wide, y - i * high), color="ink" if i in (0, n) or (header and i == 1) else "light", width=(1.0 if i in (0, n) else 0.7) * k)
    for j in range(len(widths) + 1):
        c.segment((lefts[j], y), (lefts[j], y - n * high), color="ink" if j in (0, len(widths)) else "light", width=(1.0 if j in (0, len(widths)) else 0.7) * k)
    for i, line in enumerate(table):
        for j, words in enumerate(line):
            if words:
                (say if header and i == 0 and not headmono else code)(c, (lefts[j] + lefts[j + 1]) / 2, y - (i + 0.5) * high, words, color="accent" if (i, j) in red else "ink")


def pencil(c, x, y, long, angle, k=1.0):
    """A pencil with its point at (x, y); angle is the direction from the point to the end."""
    q = put(x, y, long, angle)
    c.polygon(q([(0.20, -0.07), (0.93, -0.07), (0.93, 0.07), (0.20, 0.07)]), fill=tint("ink", 0.80), color="ink", width=0.8 * k)
    c.segment(q([(0.20, 0)])[0], q([(0.93, 0)])[0], color="ink", width=0.5 * k)
    c.polygon(q([(0, 0), (0.20, -0.07), (0.20, 0.07)]), fill="white", color="ink", width=0.8 * k)
    c.polygon(q([(0, 0), (0.07, -0.025), (0.07, 0.025)]), fill="ink", color="ink", width=0.4 * k)
    c.polygon(q([(0.93, -0.07), (1.0, -0.07), (1.0, 0.07), (0.93, 0.07)]), fill=STONE, color="ink", width=0.8 * k)


def scissors(c, x, y, s, angle=0.0, k=1.0):
    """Open scissors with their point at (x, y); angle is the direction in which they cut."""
    q = put(x, y, s, angle)
    for m in (-1, 1):
        c.polygon(q([(0, 0.16 * m), (-0.55, -0.035 * m), (-0.60, 0.05 * m), (-0.50, 0.075 * m)]), fill=GLASS, color="ink", width=0.8 * k)
        c.path(q(oval(-0.82, -0.15 * m, 0.17, 0.11)), color="ink", width=1.5 * k, closed=True)
        c.path(q([(-0.57, 0.0), (-0.68, -0.09 * m)]), color="ink", width=1.8 * k)
    c.polygon(q(oval(-0.52, 0, 0.022, 0.022, 14)), fill="ink", color=None)


def mark(c, x, y, kind, r=0.055):
    """The sign of a species: Adelie a circle, Chinstrap a square, Gentoo a triangle."""
    if kind == "Adelie":
        c.circle((x, y), r, n=30, fill=tint("series1", 0.35), color="series1", width=0.5)
    elif kind == "Chinstrap":
        r *= 0.88
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=tint("series2", 0.35), color="series2", width=0.5)
    else:
        c.polygon([(x - 1.12 * r, y - 0.80 * r), (x + 1.12 * r, y - 0.80 * r), (x, y + 1.15 * r)], fill=tint("series3", 0.35), color="series3", width=0.5)


# ------------------------------------------------------------------------------------------------ living things
def penguin(c, kind, x, y, s, k=1.0, mirror=False, fine=False):
    """A penguin that stands on (x, y), s high, and looks to the right. After photographs: the Adelie has a black head
    and a white ring round the eye, the chinstrap a white face with a thin line under the chin, the gentoo a white band over the
    eye and an orange beak."""
    q = put(x, y, s, 0, mirror)
    # the tail and the feet
    c.polygon(q([(-0.13, 0.13), (-0.29, 0.005), (-0.24, 0.005), (-0.06, 0.05)]), fill="ink", color="ink", width=0.6 * k)
    for u in (-0.045, 0.085):
        c.polygon(q([(u - 0.045, 0.0), (u + 0.045, 0.018), (u + 0.065, 0.0), (u + 0.095, 0.014), (u + 0.12, 0.0), (u + 0.05, 0.065), (u - 0.01, 0.07)]), fill=FEET, color="ink", width=0.5 * k)
    skin = sh.spline([(-0.10, 0.05), (-0.175, 0.17), (-0.200, 0.36), (-0.180, 0.54), (-0.120, 0.70), (-0.085, 0.79), (-0.080, 0.89), (-0.035, 0.965), (0.035, 0.992), (0.095, 0.970), (0.130, 0.915), (0.122, 0.850),
                      (0.115, 0.780), (0.165, 0.660), (0.205, 0.500), (0.210, 0.330), (0.180, 0.160), (0.120, 0.045)], 8, closed=True)
    c.polygon(q(skin), fill="ink", color="ink", width=0.8 * k)
    front = sh.spline([(-0.020, 0.045), (-0.075, 0.180), (-0.080, 0.360), (-0.050, 0.540), (0.010, 0.690), (0.060, 0.770), (0.100, 0.782), (0.152, 0.660), (0.192, 0.500), (0.197, 0.330), (0.168, 0.165), (0.110, 0.048)], 8, closed=True)
    c.polygon(q(front), fill="white", color=None)
    if fine:  # rows of short feathers at the edge of the belly
        rs = sh.rng("feathers", 3)
        spots = [v for v in rs.uniform((-0.06, 0.08), (0.18, 0.74), (420, 2)) if sh.inside(sh.offset(front, -0.012), [v])[0] and (0.16 - v[0]) < 0.10 * rs.rand() ** 0.5]
        for v in spots[:70]:
            c.path(q([v, v + np.array([-0.004, -0.018])]), color="light", width=0.6 * k)
    if kind == "Chinstrap":
        face = sh.spline([(0.012, 0.905), (-0.030, 0.850), (-0.030, 0.800), (0.030, 0.750), (0.106, 0.775), (0.118, 0.830), (0.126, 0.895), (0.110, 0.945), (0.060, 0.948)], 7, closed=True)
        c.polygon(q(face), fill="white", color=None)
        c.path(q(sh.spline([(-0.045, 0.872), (0.010, 0.822), (0.070, 0.806), (0.122, 0.822)], 7)), color="ink", width=0.9 * k)
    if kind == "Gentoo":
        c.polygon(q(sh.spline([(0.100, 0.935), (0.065, 0.968), (0.010, 0.972), (-0.030, 0.940), (0.020, 0.945), (0.060, 0.935)], 6, closed=True)), fill="white", color=None)
    beak = {"Adelie": [(0.122, 0.925), (0.160, 0.918), (0.205, 0.885), (0.195, 0.875), (0.120, 0.872)],
            "Chinstrap": [(0.122, 0.918), (0.170, 0.908), (0.222, 0.875), (0.212, 0.866), (0.120, 0.872)],
            "Gentoo": [(0.122, 0.922), (0.175, 0.910), (0.240, 0.872), (0.230, 0.862), (0.120, 0.872)]}[kind]
    c.polygon(q(beak), fill=FEET if kind == "Gentoo" else tint("ink", 0.25), color="ink", width=0.5 * k)
    if kind == "Adelie":
        c.polygon(q(oval(0.058, 0.918, 0.023, 0.023, 20)), fill="white", color=None)
        c.polygon(q(oval(0.060, 0.918, 0.0125, 0.0125, 14)), fill="ink", color=None)
    elif kind == "Chinstrap":
        c.polygon(q(oval(0.062, 0.912, 0.0135, 0.0135, 14)), fill="ink", color=None)
    else:
        c.polygon(q(oval(0.072, 0.912, 0.017, 0.017, 16)), fill="white", color=None)
        c.polygon(q(oval(0.074, 0.912, 0.0095, 0.0095, 12)), fill="ink", color=None)
    wing = sh.spline([(-0.095, 0.690), (-0.030, 0.600), (-0.005, 0.450), (-0.045, 0.290), (-0.085, 0.215), (-0.105, 0.300), (-0.135, 0.480), (-0.135, 0.620)], 8, closed=True)
    c.polygon(q(wing), fill="ink", color="white", width=0.7 * k)


def egg(c, x, y, s, k=1.0):
    t = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    c.polygon(np.stack([x + 0.40 * s * np.cos(t) * (1 - 0.13 * np.sin(t)), y + 0.5 * s * np.sin(t)], axis=1), fill="white", color="ink", width=0.9 * k)


def pebbles(c, x0, x1, y, r, layers=2, key="nest", k=1.0):
    """Round stones in a low heap from x0 to x1; the upper layers are shorter."""
    rs = sh.rng(key, 5)
    for layer in range(layers - 1, -1, -1):
        a, b = x0 + 1.1 * r * layer, x1 - 1.1 * r * layer
        v = a
        while v < b:
            size = r * rs.uniform(0.75, 1.15)
            c.polygon(sh.blob(size * 1.15, size * 0.82, 0.06, rs, n=30) + (v + size, y + 0.75 * size + 1.15 * r * layer), fill=tint("ink", float(rs.uniform(0.55, 0.88))), color="ink", width=0.6 * k)
            v += 1.95 * size


def _leaf(q, base, tip, wide, k):
    a, b = np.asarray(base, float), np.asarray(tip, float)
    d = b - a
    n = np.array([-d[1], d[0]])
    c_, out = q
    c_.polygon(out(sh.spline([a, a + 0.22 * d + 0.85 * wide * n, a + 0.50 * d + wide * n, b, a + 0.50 * d - wide * n, a + 0.22 * d - 0.85 * wide * n], 6, closed=True)), fill=LEAF, color="plastid", width=0.7 * k)
    c_.path(out([a, a + 0.85 * d]), color="plastid", width=0.6 * k)


def seedling(c, x, y, tall, pot=0.36, tip=True, k=1.0):
    """A bean seedling in a clay pot. The soil is at (x, y), the plant is about `tall` high. Without its tip the stem ends
    in a stump over the first leaves."""
    p = 0.5 * pot
    q = (c, put(x, y))
    stem = 0.62 * tall if tip else 0.80 * tall
    c.path(sh.spline([(x, y - 0.01), (x + 0.02, y + 0.5 * stem), (x, y + stem)], 8), color="plastid", width=2.0 * k)
    v = 0.60 * tall
    size = 0.21 * tall + 0.05
    for m in (-1, 1):
        _leaf(q, (0, v), (m * size, v + 0.42 * size), 0.40, k)
    if tip:
        c.path(sh.spline([(x, y + stem), (x - 0.01, y + 0.85 * tall), (x + 0.01, y + tall)], 6), color="plastid", width=1.4 * k)
        for m in (-1, 1):
            _leaf(q, (0.0, 0.86 * tall), (m * 0.20 * tall, tall), 0.34, k)
    else:
        c.segment((x - 0.035, y + stem), (x + 0.035, y + stem), color="ink", width=1.5 * k)
    c.polygon([(x - 0.86 * p, y - 0.02), (x + 0.86 * p, y - 0.02), (x + 0.64 * p, y - 0.80 * pot), (x - 0.64 * p, y - 0.80 * pot)], fill=CLAY, color="ink", width=0.9 * k)
    c.polygon([(x - p, y - 0.13 * pot), (x + p, y - 0.13 * pot), (x + p, y + 0.02), (x - p, y + 0.02)], fill=CLAY, color="ink", width=0.9 * k)
    c.segment((x - 0.88 * p, y + 0.022), (x + 0.88 * p, y + 0.022), color=SOIL, width=2.2 * k)


def tick(c, x, y, s, color="ink", width=2.0):
    c.path([(x - 0.45 * s, y), (x - 0.10 * s, y - 0.38 * s), (x + 0.55 * s, y + 0.48 * s)], color=color, width=width)


def lock(c, x, y, s, k=1.0):
    """A closed lock with its lower left corner at (x, y), s wide."""
    t = np.linspace(0, np.pi, 24)
    top = [(x + 0.18 * s, y + 0.7 * s)] + [(x + 0.5 * s - 0.32 * s * np.cos(a), y + (0.98 + 0.34 * np.sin(a)) * s) for a in t] + [(x + 0.82 * s, y + 0.7 * s)]
    c.path(top, color="ink", width=1.6 * k)
    c.rounded_rect(x, y, x + s, y + 0.76 * s, 0.10 * s, fill=STONE, color="ink", width=0.9 * k)
    c.circle((x + 0.5 * s, y + 0.44 * s), 0.09 * s, n=20, fill="ink", color=None)
    c.segment((x + 0.5 * s, y + 0.44 * s), (x + 0.5 * s, y + 0.2 * s), color="ink", width=1.2 * k)


__all__ = ["CLAY", "FEET", "GLASS", "HEAD", "HOLE", "LEAF", "MAIN", "STONE", "cells", "code", "egg", "head", "lock", "mark", "oval", "pebbles", "pencil", "penguin", "put", "rows", "say", "scissors", "seedling", "sheet", "tick", "w"]
