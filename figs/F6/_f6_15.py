"""Helpers shared by the figures of F6, Chapter 15, "Reading R". One unit of a drawing is one inch on the page.

The three penguins have the signs of the volume: Adelie a blue circle, Chinstrap a brown square, Gentoo a teal triangle.
"""

import csv
import os
import re

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

RAW = os.path.join(os.path.dirname(__file__), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "penguins", "extract", "penguins-raw.csv")
STONE = tint("ink", 0.72)
PALE = tint("ink", 0.92)
WOOD = tint("rna", 0.80)
FEET = tint("rna", 0.35)
KINDS = ("Adelie", "Chinstrap", "Gentoo")
HUE = {"Adelie": "series1", "Chinstrap": "series2", "Gentoo": "series3"}


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", turn=False, **kw):
    """Words at (x, y); with turn they run upwards."""
    c.text((x, y), r"\rotatebox{90}{\strut " + words + "}" if turn else r"\strut " + words, pos=pos, color=color, **kw)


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


def fit(pairs):
    """The line of least squares through (x, y): slope and start."""
    x, y = np.array(pairs, float).T
    d = x - x.mean()
    k = (d * (y - y.mean())).sum() / (d * d).sum()
    return k, y.mean() - k * x.mean()


def lines():
    """Slope, start, smallest and largest flipper for all birds and for each species, compared with the outputs of R."""
    b = birds()
    out = {"all": (*fit([v[1:] for v in b]), min(v[1] for v in b), max(v[1] for v in b))}
    for kind in KINDS:
        v = [q[1:] for q in b if q[0] == kind]
        out[kind] = (*fit(v), min(q[0] for q in v), max(q[0] for q in v))
    assert [round(float(out[k][0]), 1) for k in ("all", *KINDS)] == [49.7, 32.8, 34.6, 54.6]
    return out


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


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
    c.polygon(pts * (sx, sy) + (x, y), fill=tint(line, 0.35), color=line, width=width)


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


WING = [(-0.095, 0.690), (-0.030, 0.600), (-0.005, 0.450), (-0.045, 0.290), (-0.085, 0.215), (-0.105, 0.300), (-0.135, 0.480), (-0.135, 0.620)]


SKIN = sh.spline([(-0.10, 0.05), (-0.175, 0.17), (-0.200, 0.36), (-0.180, 0.54), (-0.120, 0.70), (-0.085, 0.79), (-0.080, 0.89), (-0.035, 0.965), (0.035, 0.992), (0.095, 0.970), (0.130, 0.915), (0.122, 0.850),
                  (0.115, 0.780), (0.165, 0.660), (0.205, 0.500), (0.210, 0.330), (0.180, 0.160), (0.120, 0.045)], 8, closed=True)


def penguin(c, kind, x, y, s, k=1.0, mirror=False, fine=False, wing=True):
    """A penguin that stands on (x, y), s high, and looks to the right. After photographs: the Adelie has a black head
    and a white ring round the eye, the chinstrap a white face with a thin line under the chin, the gentoo a white band over the
    eye and an orange beak."""
    q = put(x, y, s, 0, mirror)
    # the tail and the feet
    c.polygon(q([(-0.13, 0.13), (-0.29, 0.005), (-0.24, 0.005), (-0.06, 0.05)]), fill="ink", color="ink", width=0.6 * k)
    for u in (-0.045, 0.085):
        c.polygon(q([(u - 0.045, 0.0), (u + 0.045, 0.018), (u + 0.065, 0.0), (u + 0.095, 0.014), (u + 0.12, 0.0), (u + 0.05, 0.065), (u - 0.01, 0.07)]), fill=FEET, color="ink", width=0.5 * k)
    skin = SKIN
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


def bag(c, x, y, s, k=1.0):
    """A weigh bag that hangs from (x, y), about s wide. A dashed outline shows the bird that rests in it."""
    q = put(x, y, s)
    body = sh.spline([(0.0, 0.0), (-0.16, -0.16), (-0.36, -0.42), (-0.46, -0.78), (-0.30, -1.10), (0.0, -1.18), (0.30, -1.10), (0.46, -0.78), (0.36, -0.42), (0.16, -0.16)], 8, closed=True)
    c.polygon(q(body), fill=WOOD, color="ink", width=1.2 * k)
    for u in (-0.27, 0.27):
        c.path(q(sh.spline([(0.25 * u, -0.10), (0.75 * u, -0.45), (1.0 * u, -0.80), (0.85 * u, -1.06)], 7)), color=tint("rna", 0.45), width=0.8 * k)
    c.path(q(np.array(SKIN) * 0.88 + (0.0, -1.10)), color="ink", width=0.9 * k, dash="dashed", closed=True)
    c.polygon(q([(-0.075, 0.02), (0.075, 0.02), (0.06, -0.10), (-0.06, -0.10)]), fill=tint("rna", 0.45), color="ink", width=0.8 * k)


def scale(c, x, top, tall, part, k=1.0):
    """A spring scale: a tube that hangs from (x, top), `tall` long, with its pointer at `part` of the way down."""
    c.path(oval(x, top - 0.055, 0.055, 0.055), color="ink", width=1.3 * k, closed=True)
    a, b = top - 0.11, top - tall
    c.rounded_rect(x - 0.105, b, x + 0.105, a, 0.04, fill="white", color="ink", width=1.0 * k)
    c.segment((x, a - 0.07), (x, b + 0.09), color=STONE, width=2.4 * k)
    n = 10
    for i in range(n + 1):
        v = a - 0.08 - (a - b - 0.18) * i / n
        c.segment((x + 0.105, v), (x + (0.03 if i % 5 == 0 else 0.06), v), color="ink", width=0.7 * k)
    v = a - 0.08 - (a - b - 0.18) * part
    c.segment((x - 0.10, v), (x + 0.10, v), color="ink", width=2.2 * k)
    c.segment((x, b), (x, b - 0.09), color="ink", width=1.4 * k)


__all__ = ["FEET", "HUE", "KINDS", "PALE", "STONE", "WOOD", "bag", "birds", "code", "fit", "head", "lines", "mark", "oval", "penguin", "put", "rect", "ruler", "say", "scale", "sh", "sheet", "w"]
