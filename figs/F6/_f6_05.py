"""Helpers shared by the figures of F6, Chapter 5, "Many things". One unit of a drawing is one inch on the page.

A slice is a row of boxes with their numbers below and a small box, with the name above it, that points to the row. A
map is a card with two columns. A struct is one box with named parts. A new or changed value stands on a tint. A bird
looks to the right and stands with its feet at (x, y); s is the length of its body or, for the penguin, its height.
"""

import csv
import math
import pathlib

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

NEW = tint("accent", 0.80)
CARD = tint("ink", 0.94)
CASE = tint("ink", 0.80)
LEAF = tint("plastid", 0.35)
PALE = tint("plastid", 0.62)
GRASS = tint("wall", 0.25)
LAWN = tint("wall", 0.80)
BROWN = tint("membrane", 0.30)
WOOD = tint("membrane", 0.62)

DATA = "data/F6/aspen-quadrats/extract/species-area.csv"


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def code(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0, mirror=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def oval(x, y, a, b, n=30):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


# ------------------------------------------------------------------------------------------------ values in memory
def row(c, x, y, words, wide=0.6, high=0.28, new=(), numbers=True, mono=True):
    """A row of boxes with the values, its lower left corner at (x, y). new are the numbers of the boxes on a tint."""
    for i, one in enumerate(words):
        a = x + i * wide
        c.polygon([(a, y), (a + wide, y), (a + wide, y + high), (a, y + high)], fill=NEW if i in new else "white", color="ink", width=0.9)
        (code if mono else say)(c, a + wide / 2, y + high / 2, one)
        if numbers:
            say(c, a + wide / 2, y - 0.11, str(i), color="muted")


def small(c, x, y, name, words, to=None, wide=0.62, high=0.28, bend=None):
    """The small box of a slice: the name above, the words inside, and an arrow to the point `to`."""
    c.rounded_rect(x, y, x + wide, y + high, 0.05, fill=tint("water", 0.85), color="ink", width=0.9)
    if words:
        say(c, x + wide / 2, y + high / 2, words)
    code(c, x + wide / 2, y + high + 0.12, name)
    if to is not None:
        c.arrow((x + wide, y + high / 2), to, width=1.1)


def card(c, x, y, lines, left=1.0, right=0.36, high=0.22, new=(), heads=("key", "value"), mono=True):
    """A map: a card with two columns, its upper left corner at (x, y)."""
    n = len(lines)
    top = 0.22
    c.rounded_rect(x, y - top - n * high - 0.05, x + left + right, y, 0.05, fill="white", color="ink", width=1.0)
    c.polygon([(x + 0.01, y - top), (x + left + right - 0.01, y - top), (x + left + right - 0.01, y - 0.05), (x + left + right - 0.05, y - 0.01), (x + 0.05, y - 0.01), (x + 0.01, y - 0.05)], fill=CARD, color=None)
    for i in new:
        v = y - top - i * high
        c.polygon([(x + 0.012, v - high), (x + left + right - 0.012, v - high), (x + left + right - 0.012, v), (x + 0.012, v)], fill=NEW, color=None)
    c.segment((x, y - top), (x + left + right, y - top), color="ink", width=0.8)
    c.segment((x + left, y), (x + left, y - top - n * high - 0.05), color="ink", width=0.8)
    say(c, x + 0.05, y - top / 2, heads[0], pos="right")
    say(c, x + left + right / 2, y - top / 2, heads[1])
    for i, (key, value) in enumerate(lines):
        v = y - top - (i + 0.5) * high - 0.01
        say(c, x + 0.05, v, key, pos="right")
        say(c, x + left + right / 2, v, value)


def struct(c, x, y, name, parts, left=0.66, right=0.72, high=0.25):
    """A struct: one box with named parts, its lower left corner at (x, y), the name above."""
    n = len(parts)
    c.rounded_rect(x, y, x + left + right, y + n * high, 0.06, fill=tint("water", 0.88), color="ink", width=1.4)
    for i, (part, value) in enumerate(parts):
        v = y + (n - 1 - i) * high
        c.polygon([(x + left, v + 0.035), (x + left + right - 0.05, v + 0.035), (x + left + right - 0.05, v + high - 0.035), (x + left, v + high - 0.035)], fill="white", color="ink", width=0.7)
        code(c, x + left - 0.03, v + high / 2, part, pos="left")
        code(c, x + left + right / 2 - 0.025, v + high / 2, value)
    if name:
        code(c, x + (left + right) / 2, y + n * high + 0.12, name)


def mark(c, x, y, kind, r=0.055):
    """The sign of a species: Adelie a circle, Chinstrap a square, Gentoo a triangle."""
    if kind == "Adelie":
        c.circle((x, y), r, fill="series1", color="series1", width=0.6)
    elif kind == "Chinstrap":
        r *= 0.9
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="series2", color="series2", width=0.6)
    else:
        c.polygon([(x - 1.15 * r, y - 0.85 * r), (x + 1.15 * r, y - 0.85 * r), (x, y + 1.15 * r)], fill="series3", color="series3", width=0.6)


# ------------------------------------------------------------------------------------------------ birds
def _songbird(c, q, k, back, belly, tail):
    """The parts that a sparrow and a bulbul share: legs, tail, body and wing. The feet are at (0, 0)."""
    for u in (-0.02, 0.07):
        c.path(q([(u, 0.16), (u + 0.02, 0.0)]), color=BROWN, width=1.0 * k)
        c.path(q([(u - 0.04, 0.0), (u + 0.09, 0.0)]), color=BROWN, width=0.9 * k)
    c.polygon(q(tail), fill=back, color="ink", width=0.7 * k)
    body = sh.spline([(0.42, 0.62), (0.34, 0.71), (0.21, 0.74), (0.09, 0.66), (-0.10, 0.48), (-0.32, 0.28), (-0.20, 0.17), (0.02, 0.13), (0.22, 0.22), (0.34, 0.40), (0.39, 0.53)], 8, closed=True)
    c.polygon(q(body), fill=belly, color="ink", width=0.8 * k)


def sparrow(c, x, y, s, k=1.0, mirror=False):
    """A tree sparrow: chestnut cap, a black spot on the white cheek, a black bib, streaks on the wing."""
    q = put(x, y, s, 0, mirror)
    _songbird(c, q, k, BROWN, tint("membrane", 0.86), [(-0.22, 0.34), (-0.62, 0.16), (-0.60, 0.07), (-0.20, 0.20)])
    c.polygon(q(sh.spline([(0.41, 0.63), (0.34, 0.71), (0.21, 0.74), (0.09, 0.66), (0.04, 0.60), (0.20, 0.64), (0.33, 0.63)], 6, closed=True)), fill=tint("rna", 0.05), color="ink", width=0.4 * k)
    c.polygon(q(sh.spline([(0.10, 0.52), (-0.08, 0.47), (-0.44, 0.17), (-0.18, 0.20), (0.06, 0.32)], 7, closed=True)), fill=tint("membrane", 0.45), color="ink", width=0.6 * k)
    for a, b in (((0.02, 0.46), (-0.20, 0.28)), ((0.05, 0.40), (-0.12, 0.25))):
        c.segment(q([a])[0], q([b])[0], color="ink", width=0.7 * k)
    c.polygon(q(oval(0.18, 0.54, 0.045, 0.04)), fill="ink", color=None)
    c.polygon(q(sh.spline([(0.42, 0.58), (0.39, 0.48), (0.34, 0.45), (0.35, 0.55)], 5, closed=True)), fill="ink", color=None)
    c.polygon(q([(0.40, 0.65), (0.52, 0.595), (0.41, 0.565)]), fill="ink", color="ink", width=0.4 * k)
    c.polygon(q(oval(0.31, 0.625, 0.022, 0.022, 14)), fill="ink", color=None)


def bulbul(c, x, y, s, k=1.0):
    """A red-whiskered bulbul: a pointed black crest, a red spot and a white cheek, dark above and white below."""
    q = put(x, y, s)
    dark = tint("ink", 0.20)
    c.polygon(q([(0.12, 0.69), (0.10, 0.98), (0.24, 0.86), (0.36, 0.68)]), fill=dark, color="ink", width=0.6 * k)
    _songbird(c, q, k, dark, "white", [(-0.22, 0.34), (-0.70, 0.10), (-0.67, 0.02), (-0.20, 0.20)])
    c.polygon(q(sh.spline([(0.41, 0.64), (0.34, 0.71), (0.21, 0.74), (0.09, 0.66), (0.02, 0.56), (0.14, 0.60), (0.32, 0.62)], 6, closed=True)), fill=dark, color=None)
    c.polygon(q(sh.spline([(0.08, 0.60), (-0.08, 0.48), (-0.44, 0.17), (-0.18, 0.20), (0.06, 0.34)], 7, closed=True)), fill=tint("membrane", 0.15), color="ink", width=0.6 * k)
    c.polygon(q(oval(0.20, 0.60, 0.045, 0.028)), fill=tint("energy", 0.05), color=None)
    c.path(q([(0.35, 0.53), (0.24, 0.49), (0.15, 0.50)]), color="ink", width=0.9 * k)
    c.polygon(q([(0.40, 0.65), (0.53, 0.60), (0.41, 0.57)]), fill="ink", color="ink", width=0.4 * k)
    c.polygon(q(oval(0.32, 0.64, 0.02, 0.02, 14)), fill="white", color=None)


def dove(c, x, y, s, k=1.0):
    """A spotted dove: a small head, a long tail, and the dark patch with white dots on the neck."""
    q = put(x, y, s)
    grey, rose = tint("membrane", 0.50), tint("signal", 0.72)
    for u in (0.0, 0.08):
        c.path(q([(u, 0.14), (u + 0.02, 0.0)]), color="accent", width=1.0 * k)
        c.path(q([(u - 0.04, 0.0), (u + 0.09, 0.0)]), color="accent", width=0.9 * k)
    c.polygon(q([(-0.30, 0.36), (-0.90, 0.20), (-0.92, 0.10), (-0.28, 0.18)]), fill=grey, color="ink", width=0.7 * k)
    c.polygon(q(sh.spline([(0.42, 0.74), (0.35, 0.82), (0.24, 0.80), (0.16, 0.66), (-0.02, 0.54), (-0.34, 0.36), (-0.36, 0.22), (-0.06, 0.11), (0.20, 0.16), (0.36, 0.34), (0.36, 0.54), (0.38, 0.66)], 8, closed=True)), fill=rose, color="ink", width=0.8 * k)
    c.polygon(q(sh.spline([(0.12, 0.50), (-0.08, 0.50), (-0.56, 0.22), (-0.22, 0.18), (0.08, 0.26)], 7, closed=True)), fill=grey, color="ink", width=0.6 * k)
    c.polygon(q(sh.spline([(0.27, 0.68), (0.17, 0.66), (0.08, 0.56), (0.20, 0.52), (0.29, 0.58)], 6, closed=True)), fill="ink", color=None)
    c.stipple(q([(0.20, 0.63), (0.25, 0.62), (0.16, 0.585), (0.21, 0.575), (0.26, 0.57)]), 0.024 * s, color="white", layer=MAIN)
    c.polygon(q([(0.41, 0.77), (0.52, 0.735), (0.42, 0.72)]), fill="ink", color="ink", width=0.4 * k)
    c.polygon(q(oval(0.335, 0.755, 0.022, 0.022, 14)), fill="ink", color=None)


def egret(c, x, y, s, k=1.0):
    """A great egret: white, with a long bent neck, a yellow beak and black legs."""
    q = put(x, y, s)
    for u in (0.0, 0.10):
        c.path(q([(u, 0.44), (u + 0.02, 0.22), (u, 0.0), (u + 0.09, 0.0)]), color="ink", width=1.0 * k)
    neck = sh.spline([(0.14, 0.56), (0.27, 0.66), (0.20, 0.80), (0.15, 0.92), (0.23, 1.01)], 8)
    c.polygon(q(sh.tube(neck, np.linspace(0.12, 0.055, len(neck)))), fill="white", color="ink", width=0.8 * k)
    c.polygon(q(sh.spline([(0.22, 0.58), (0.10, 0.66), (-0.12, 0.62), (-0.42, 0.40), (-0.12, 0.38), (0.12, 0.42)], 8, closed=True)), fill="white", color="ink", width=0.8 * k)
    c.path(q(sh.spline([(0.08, 0.58), (-0.12, 0.50), (-0.34, 0.41)], 6)), color="muted", width=0.7 * k)
    c.polygon(q([(0.27, 1.05), (0.50, 0.985), (0.27, 0.97)]), fill=tint("rna", 0.25), color="ink", width=0.6 * k)
    c.polygon(q(oval(0.235, 1.01, 0.065, 0.045)), fill="white", color="ink", width=0.8 * k)
    c.polygon(q(oval(0.25, 1.02, 0.013, 0.013, 12)), fill="ink", color=None)


BIRDS = {"sparrow": sparrow, "dove": dove, "egret": egret, "bulbul": bulbul}


def gentoo(c, x, y, s, k=1.0, mirror=False):
    """A gentoo penguin that stands: black above, white below, a white band over the eye, orange beak and feet."""
    q = put(x, y, s, 0, mirror)
    c.polygon(q([(-0.14, 0.12), (-0.30, 0.01), (-0.08, 0.04)]), fill="ink", color="ink", width=0.6 * k)
    for u in (-0.05, 0.09):
        c.polygon(q([(u - 0.05, 0.0), (u + 0.11, 0.0), (u + 0.03, 0.07)]), fill=tint("rna", 0.25), color="ink", width=0.5 * k)
    c.polygon(q(sh.spline([(-0.13, 0.05), (-0.20, 0.22), (-0.20, 0.46), (-0.13, 0.66), (-0.09, 0.78), (-0.09, 0.90), (0.01, 0.985), (0.12, 0.95), (0.155, 0.87), (0.12, 0.77), (0.17, 0.62), (0.21, 0.42), (0.20, 0.20), (0.13, 0.05)], 8, closed=True)), fill="ink", color="ink", width=0.8 * k)
    c.polygon(q(sh.spline([(-0.01, 0.045), (-0.07, 0.22), (-0.05, 0.46), (0.03, 0.66), (0.10, 0.715), (0.155, 0.61), (0.197, 0.42), (0.187, 0.20), (0.12, 0.05)], 8, closed=True)), fill="white", color=None)
    c.polygon(q(sh.spline([(-0.09, 0.62), (-0.03, 0.46), (-0.03, 0.30), (-0.07, 0.16), (-0.12, 0.28), (-0.14, 0.46)], 8, closed=True)), fill="ink", color="white", width=0.6 * k)
    c.path(q(sh.spline([(0.085, 0.935), (0.02, 0.955), (-0.035, 0.925)], 6)), color="white", width=2.0 * k)
    c.polygon(q([(0.14, 0.915), (0.29, 0.865), (0.145, 0.845)]), fill=tint("rna", 0.25), color="ink", width=0.5 * k)
    c.polygon(q(oval(0.085, 0.89, 0.017, 0.017, 14)), fill="white", color=None)


# ------------------------------------------------------------------------------------------------ plants from the side
def _leaf(base, tip, wide):
    a, b = np.asarray(base, float), np.asarray(tip, float)
    d = b - a
    n = np.array([-d[1], d[0]])
    return sh.spline([a, a + 0.45 * d + wide * n, b, a + 0.45 * d - wide * n], 5, closed=True)


def plant(c, kind, x, y, s, k=1.0, mirror=False):
    """A low plant that stands at (x, y), about s high: grass, fern, round, flower or narrow."""
    q = put(x, y, s, 0, mirror)
    if kind == "grass":
        for u, v in ((-0.42, 0.62), (-0.25, 0.88), (-0.08, 1.0), (0.10, 0.95), (0.26, 0.80), (0.44, 0.55)):
            c.path(q(sh.spline([(u * 0.12, 0), (u * 0.35, v * 0.55), (u, v)], 6)), color=GRASS, width=1.3 * k)
    elif kind == "fern":
        stem = sh.spline([(0, 0), (0.02, 0.5), (0.0, 1.0)], 10)
        c.path(q(stem), color="plastid", width=0.9 * k)
        for v in np.linspace(0.36, 0.95, 7):
            r = 0.55 * (1.06 - v) ** 0.75
            for m in (-1, 1):
                c.polygon(q(_leaf((0.01, v), (0.01 + m * r, v + 0.10), 0.13)), fill=LEAF, color=None)
    elif kind == "round":
        for u, v in ((-0.30, 0.42), (0.28, 0.40), (-0.02, 0.70), (-0.14, 0.24), (0.15, 0.22)):
            c.path(q([(0, 0), (u, v)]), color="plastid", width=0.8 * k)
            c.polygon(q(oval(u, v, 0.17, 0.13)), fill=PALE, color="plastid", width=0.7 * k)
    elif kind == "flower":
        for m in (-1, 1):
            c.polygon(q(_leaf((0, 0.05), (m * 0.32, 0.30), 0.18)), fill=LEAF, color=None)
        for u, v in ((0.0, 0.92), (-0.22, 0.66), (0.24, 0.70)):
            c.path(q(sh.spline([(0, 0), (u * 0.4, v * 0.5), (u, v)], 5)), color="plastid", width=0.8 * k)
            for a in np.arange(5) * 72 + 90:
                p = sh.polar_point(0.075, a)
                c.polygon(q(oval(u + p[0], v + p[1], 0.055, 0.055, 14)), fill="white", color="signal", width=0.6 * k)
            c.polygon(q(oval(u, v, 0.035, 0.035, 12)), fill=tint("rna", 0.15), color=None)
    elif kind == "narrow":
        c.path(q([(0, 0), (0.02, 0.95)]), color="plastid", width=0.9 * k)
        for i, v in enumerate(np.linspace(0.12, 0.88, 6)):
            m = -1 if i % 2 else 1
            c.polygon(q(_leaf((0.01, v), (m * 0.36, v + 0.18), 0.10)), fill=LEAF, color=None)
    else:
        raise ValueError(kind)


# ------------------------------------------------------------------------------------------------ plants from above
def top(c, kind, x, y, r, k=1.0, turn=0.0):
    """A plant seen from above, r wide from its middle: grass, clover, plantain, daisy, dandelion or moss."""
    q = put(x, y, r, turn)
    if kind == "grass":
        for a in np.arange(9) * 40 + 7:
            p = sh.polar_point(0.95, a)
            c.path(q(sh.spline([(0, 0), p * 0.5 + (0.06, 0.04), p], 5)), color=GRASS, width=1.2 * k)
    elif kind == "clover":
        for a in (90, 210, 330):
            p, n = sh.polar_point(1, a), sh.polar_point(1, a + 90)
            heart = [0.05 * p, 0.45 * p + 0.42 * n, 0.92 * p + 0.30 * n, 0.80 * p, 0.92 * p - 0.30 * n, 0.45 * p - 0.42 * n]
            c.polygon(q(sh.spline(heart, 6, closed=True)), fill=PALE, color="plastid", width=0.7 * k)
    elif kind == "plantain":
        for a in np.arange(6) * 60 + 12:
            c.polygon(q(_leaf((0, 0), sh.polar_point(1.0, a), 0.20)), fill=LEAF, color="plastid", width=0.6 * k)
            c.segment(q([(0, 0)])[0], q([sh.polar_point(0.8, a)])[0], color="white", width=0.4 * k)
    elif kind == "daisy":
        for a in np.arange(12) * 30:
            c.polygon(q(_leaf(sh.polar_point(0.2, a), sh.polar_point(0.98, a), 0.17)), fill="white", color="muted", width=0.5 * k)
        c.polygon(q(oval(0, 0, 0.33, 0.33)), fill=tint("rna", 0.25), color="ink", width=0.5 * k)
    elif kind == "dandelion":
        for a in np.arange(5) * 72 + 20:
            u = np.linspace(0.12, 1.0, 9)
            half = np.where(np.arange(9) % 2, 0.23, 0.07) * np.array([0.5, 0.7, 0.8, 0.9, 1, 1, 1, 1, 0])
            pts = np.vstack([np.stack([u, half], 1), np.stack([u, -half], 1)[::-1]])
            c.polygon(q(sh.place(pts, (0, 0), a)), fill=GRASS, color="plastid", width=0.5 * k)
        c.polygon(q(oval(0, 0, 0.16, 0.16)), fill=tint("rna", 0.45), color="ink", width=0.4 * k)
    elif kind == "moss":
        rs = sh.rng("moss", 3)
        c.polygon(q(sh.blob(0.85, 0.7, 0.12, rs)), fill=tint("plastid", 0.72), color="plastid", width=0.6 * k)
        spots = [(u, v) for u, v in rs.uniform(-0.7, 0.7, (60, 2)) if (u / 0.68) ** 2 + (v / 0.55) ** 2 < 1]
        c.stipple(q(spots), 0.11 * r, color="plastid", layer=MAIN)
    else:
        raise ValueError(kind)


# ------------------------------------------------------------------------------------------------ the data and the line
def plots(root=None):
    """The 19 rows of the table of 1922: the area in square metres and the mean number of species."""
    path = pathlib.Path(root or pathlib.Path(__file__).resolve().parents[2]) / DATA
    with open(path, encoding="utf-8") as f:
        return [(float(r["area_m2"]), float(r["species_contiguous"])) for r in csv.DictReader(line for line in f if not line.startswith("#"))]


def fit(points):
    x, y = np.log(np.array(points)).T
    b = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    a = y.mean() - b * x.mean()
    assert abs(b - 0.33336) < 1e-4 and abs(a - 1.55897) < 1e-4
    return a, b


def power(v):
    return math.log10(v)
