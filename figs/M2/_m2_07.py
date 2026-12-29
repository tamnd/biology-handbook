"""Helpers of the figures of M2, Chapter 7, "The respiratory chain". One unit of a drawing is one inch on the page.

The outlines of the complexes come from data/M2/respiratory-complexes (human structures, in nanometres; y points into the
matrix, 0 is the middle of the membrane). Proteins are plum, the membrane is brown, electrons and their carriers are
series5, protons are blue (water)."""

import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from _m2_map import coin, diamond, inch, metabolic_map, square  # noqa: F401
from bhb.figlib import BACK, tint
from bhb.figlib.bio import shape as sh

DATA = Path(__file__).resolve().parents[2] / "data/M2/respiratory-complexes/extract"
GREY, PALE, FAINT, PLUM = tint("ink", 0.42), tint("muted", 0.80), tint("muted", 0.90), tint("protein", 0.74)
RED, OIL, WATER = "series5", tint("membrane", 0.62), "water"
THICK = 3.6  # nm, between the heads of the two layers
I, II, III, IV, SYN, CYTC = "5XTD", "8GS8", "5XTE", "5Z62", "8H9S", "3ZCF"


def _read():
    out, dots = defaultdict(lambda: defaultdict(list)), defaultdict(list)
    with open(DATA / "outlines.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out[r["structure"]][int(r["ring"])].append((float(r["x"]), float(r["y"])))
    with open(DATA / "groups.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            dots[r["structure"]].append((r["group"], float(r["x"]), float(r["y"])))
    return {k: [np.array(v[n]) for n in sorted(v)] for k, v in out.items()}, dots


SHAPE, DOTS = _read()


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines: "the first|the second". The Vietnamese key has two backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def protein(c, code, at, s, turn=0.0, fill=PLUM, color="protein", width=0.8, dots=True, hot=None):
    """A complex with its place in the membrane at `at`; s inches for one nanometre, turned by `turn` degrees. Gives back
    a function from the nanometres of the structure to the page. `hot` is the colour of its electron groups."""
    a = math.radians(turn)
    m = s * np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])

    def to(x, y):
        return np.asarray(at, float) + m @ np.array([x, y])

    c.shapes([np.asarray(at, float) + ring @ m.T for ring in SHAPE[code]], fill=fill, color=color, width=width, layer=2)
    if dots:
        for _, x, y in DOTS[code]:
            c.circle(to(x, y), max(0.02, 0.45 * s), n=16, fill=hot or RED, color=hot or RED, width=0.2, layer=4)
    return to


def membrane(c, pts, s, layer=BACK, thick=THICK):
    """The two layers of lipids along the line pts, 3.6 nm thick: oil in the middle, a line of heads on both sides."""
    pts = np.asarray(pts, float)
    up, down = (sh.offset(pts, k * thick * s / 2, closed=False) for k in (1, -1))
    c.path(np.vstack([up, down[::-1]]), closed=True, fill=OIL, color=None, layer=layer)
    for side in (up, down):
        c.path(side, color="membrane", width=1.2, layer=layer)


def quinone(c, p, s, full=True, r=0.036):
    """Ubiquinone in the membrane: a ring with its long tail."""
    x, y = p
    t = np.linspace(0, 1, 7)
    c.path(np.stack([x + r + 0.11 * t, y + 0.016 * (-1.0) ** np.arange(7)], axis=1), color=RED, width=0.8, layer=4)
    c.circle(p, r, n=24, fill=RED if full else "white", color=RED, width=0.9, layer=5)


def proton(c, p, r=0.062):
    c.circle(p, r, n=24, fill="white", color=WATER, width=1.0, layer=5)
    c.segment((p[0] - 0.55 * r, p[1]), (p[0] + 0.55 * r, p[1]), color=WATER, width=0.9, layer=6)
    c.segment((p[0], p[1] - 0.55 * r), (p[0], p[1] + 0.55 * r), color=WATER, width=0.9, layer=6)


def electron(c, p, r=0.045):
    c.circle(p, r, n=24, fill=RED, color=RED, width=0.5, layer=6)


def carrier(c, p, full, r=0.09, color=RED):
    """A carrier in a table: full of electrons or empty."""
    c.circle(p, r, n=32, fill=color if full else "white", color=color, width=1.2, layer=5)


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    kw.setdefault("arrow", "->")
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, **kw)


def cross(c, p, r=0.1, color="ink", width=2.4):
    x, y = p
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width, layer=8)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width, layer=8)


class Plot:
    """A graph inside a drawing in inches: P(x, y) gives the place of a data point."""

    def __init__(self, c, box, xr, yr):
        self.c, self.box, self.xr, self.yr = c, box, xr, yr

    def __call__(self, x, y):
        (a, b, d, e), (x0, x1), (y0, y1) = self.box, self.xr, self.yr
        return (a + (d - a) * (x - x0) / (x1 - x0), b + (e - b) * (y - y0) / (y1 - y0))
