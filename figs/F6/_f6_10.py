"""Helpers shared by the figures of F6, Chapter 10, "Pictures of data". One unit of a drawing is one inch on the page.

The three penguins have the signs of the volume: Adelie a blue circle, Chinstrap a brown square, Gentoo a teal triangle.
"""

import csv
import os
import re

import numpy as np

from bhb.figlib import style, tint
from bhb.figlib.bio import shape as sh

RAW = os.path.join(os.path.dirname(__file__), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "penguins", "extract", "penguins-raw.csv")
STONE = tint("ink", 0.72)
GLASS = tint("ink", 0.94)
WOOD = tint("rna", 0.80)
LEAF = tint("plastid", 0.55)
CLAY = tint("rna", 0.55)
SOIL = tint("ink", 0.35)
FEET = tint("rna", 0.35)
HUE = {"Adelie": "series1", "Chinstrap": "series2", "Gentoo": "series3"}
SPOONS = [0, 2, 4, 6, 8]
ABSORB = [0.000, 0.124, 0.243, 0.362, 0.486]
THURSDAY = [
    "........................", "...........g............", "...........ggggg........", "......g...gg..gggg......",
    ".....gggggg....ggg......", "....gggggggg..gggg......", "mmmmmmmmmmmmmmmmmmmmgg..", "...ggggggggggggggggggg..",
    "....ggggggggggggggggg...", ".....g..gggggg....gg....", "........gggggg..........", ".......gggggg...........",
    "..........gggg..........", "........................"]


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


def birds():
    """The 342 birds with both numbers: species, flipper length in mm, body mass in g, in the order of the table."""
    out = []
    with open(RAW, encoding="utf8", newline="") as f:
        for r in csv.DictReader(f):
            a, b = r["Flipper Length (mm)"], r["Body Mass (g)"]
            if a != "NA" and b != "NA":
                out.append((r["Species"].split()[0], float(a), float(b)))
    assert len(out) == 342 and out[0] == ("Adelie", 181.0, 3750.0)
    return out


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def card(c, x, y, wide, words, name="", tall=0.27):
    """A card with one measured value; (x, y) is its middle."""
    c.rounded_rect(x - wide / 2, y - tall / 2, x + wide / 2, y + tall / 2, 0.05, fill="white", color="ink", width=1.0)
    say(c, x, y, words)
    if name:
        say(c, x, y + tall / 2 + 0.12, name)


def mark(c, x, y, kind, r=0.055, hue=None, width=0.5, sx=1.0, sy=1.0):
    """The sign of a species: Adelie a circle, Chinstrap a square, Gentoo a triangle. hue replaces the colour; sx and sy
    are the units of the canvas in one inch, for a canvas with axes."""
    line = hue or HUE[kind]
    if kind == "Adelie":
        pts = oval(0, 0, r, r, 28)
    elif kind == "Chinstrap":
        r *= 0.88
        pts = np.array([(-r, -r), (r, -r), (r, r), (-r, r)])
    else:
        pts = np.array([(-1.12 * r, -0.80 * r), (1.12 * r, -0.80 * r), (0, 1.15 * r)])
    c.polygon(pts * (sx, sy) + (x, y), fill="#" + style.tint(line, 0.35) if line.startswith("#") else tint(line, 0.35), color=line, width=width)


def ruler(c, p, q, wide, ticks, long=5, k=1.0, side=1):
    """A ruler from p to q with `ticks` parts; its measuring edge is the line p q and its body lies to the right of the way
    from p to q (side=1) or to the left."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.hypot(*(q - p))
    n = np.array([d[1], -d[0]]) * side
    c.polygon([p, q, q + n * wide, p + n * wide], fill=WOOD, color="ink", width=0.8 * k)
    for i in range(1, ticks):
        a = p + (q - p) * i / ticks
        c.segment(tuple(a), tuple(a + n * wide * (0.55 if i % long == 0 else 0.30)), color="ink", width=0.6 * k)


def sheet(c, x, y, wide, tall, lines=0, k=1.0, fold=0.13, long=(0.72, 0.60, 0.74, 0.50, 0.66)):
    """A sheet of paper with a folded corner; (x, y) is its lower left corner."""
    f = min(fold, 0.25 * wide)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall - f), (x + wide - f, y + tall), (x, y + tall)], fill="white", color="ink", width=1.0 * k)
    c.polygon([(x + wide - f, y + tall), (x + wide - f, y + tall - f), (x + wide, y + tall - f)], fill=STONE, color="ink", width=0.8 * k)
    for i in range(lines):
        v = y + tall - 1.35 * f - (i + 0.3) * (tall - 1.7 * f) / lines
        c.segment((x + 0.12 * wide, v), (x + (0.12 + long[i % len(long)]) * wide, v), color="muted", width=1.2 * k)


# ------------------------------------------------------------------------------------------------ living things
WING = [(-0.095, 0.690), (-0.030, 0.600), (-0.005, 0.450), (-0.045, 0.290), (-0.085, 0.215), (-0.105, 0.300), (-0.135, 0.480), (-0.135, 0.620)]


def penguin(c, kind, x, y, s, k=1.0, mirror=False, fine=False, wing=True):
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
    if wing:
        c.polygon(q(sh.spline(WING, 8, closed=True)), fill="ink", color="white", width=0.7 * k)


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


# ------------------------------------------------------------------------------------------------ the photograph
def pixel(x, y):
    """The colour of a pixel of Thursday's leaf by the rule of examples/F6/c10leaf/make: red, green, blue."""
    d = (7 * x + 5 * y) % 23
    return tuple(v + d for v in {"g": (50, 110, 40), "m": (140, 180, 100), ".": (230, 229, 222)}[THURSDAY[y][x]])


def hexa(rgb):
    return "#" + "".join(f"{int(round(v)):02X}" for v in rgb)


def pixels(c, x0, y0, side, xs, ys, line=None, width=0.4):
    """The pixels xs by ys of the leaf as squares; (x0, y0) is the upper left corner of the first one."""
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            a, b, h = x0 + i * side, y0 - j * side, hexa(pixel(x, y))
            c.polygon([(a, b), (a + side, b), (a + side, b - side), (a, b - side)], fill=h, color=line or h, width=width if line else 0.2)


# ------------------------------------------------------------------------------------------------ the cups of dye
def cup(c, x, y, r, spoons, k=1.0, square=True):
    """A cup from above. The colour follows the rule of examples/F6/c10dye/make for this number of spoons."""
    c.circle((x, y), r, n=60, fill="white", color="ink", width=1.0 * k)
    c.circle((x, y), 0.86 * r, n=60, fill=hexa((238 * 10 ** (-0.060 * spoons), 238 * 10 ** (-0.022 * spoons), 235 * 10 ** (-0.004 * spoons))), color=tint("ink", 0.55), width=0.6 * k)
    if square:
        e = 0.27 * r
        c.path([(x - e, y - e), (x + e, y - e), (x + e, y + e), (x - e, y + e)], color="ink", width=0.9 * k, closed=True)


__all__ = ["ABSORB", "CLAY", "FEET", "GLASS", "HUE", "LEAF", "SPOONS", "STONE", "WING", "WOOD", "birds", "card", "code", "cup", "head", "hexa", "mark", "oval", "penguin", "pixel", "pixels", "put", "rect", "ruler", "say",
           "seedling", "sh", "sheet", "w"]
