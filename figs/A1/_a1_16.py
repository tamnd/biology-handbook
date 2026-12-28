"""Helpers shared by the figures of A1, Chapter 16, "How many kinds are there".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper. An animal is drawn once in
its own units, about one unit long, and placed with `at(points, x, y, s)`."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

BROWN = "membrane"         # the small moth, wood, caterpillars
GREEN = "plastid"          # leaves, the sponge
BLUE = "water"             # water, light
RED = "rna"                # flesh of soft animals
PLUM = "signal"            # a second soft colour


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(np.asarray(pts, dtype=float), (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def ellipse(a, b, n=30, x=0.0, y=0.0):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def both(half):
    """A closed outline from its upper half, mirrored at the x axis."""
    return list(half) + [(p, -q) for p, q in reversed(half) if abs(q) > 1e-9]


class Pen:
    """A pen for one animal: it puts points in the units of the animal onto the canvas."""

    def __init__(self, c, x, y, s, angle=0.0, mirror=False):
        self.c, self.x, self.y, self.s, self.angle, self.mirror = c, x, y, s, angle, mirror

    def put(self, pts):
        return at(pts, self.x, self.y, self.s, angle=self.angle, mirror=self.mirror)

    def poly(self, pts, fill=None, color="ink", width=0.6):
        self.c.polygon(self.put(pts), fill=fill, color=color, width=width)

    def blob(self, pts, fill=None, color="ink", width=0.6):
        self.c.spline(self.put(pts), closed=True, fill=fill, color=color, width=width)

    def line(self, pts, color="ink", width=0.6):
        self.c.path(self.put(pts), color=color, width=width)

    def disc(self, x, y, r, fill="ink", color=None, width=0.5, n=14):
        self.c.polygon(self.put(ellipse(r, r, n=n, x=x, y=y)), fill=fill, color=color, width=width)

    def legs(self, xs, reach=0.34, back=0.1, start=0.05, width=0.6):
        for q in xs:
            for m in (-1, 1):
                lean = back if q < 0 else -back
                self.line([(q, m * start), (q - lean * 0.6, m * reach * 0.62), (q - lean * 1.6, m * reach)], width=width)


# --- insects, head to the right ---------------------------------------------------------------------------------------

def moth(c, x, y, s, angle=0.0, colour=BROWN, light=0.35):
    """A small moth at rest with narrow folded wings."""
    p = Pen(c, x, y, s, angle)
    for m in (-1, 1):
        p.line([(0.4, 0.04 * m), (0.3, 0.16 * m), (0.05, 0.27 * m)], width=0.5)
    p.blob(both([(0.42, 0.0), (0.34, 0.1), (0.1, 0.16), (-0.25, 0.17), (-0.5, 0.12), (-0.56, 0.0)]), fill=tint(colour, light))
    p.line([(0.24, 0), (-0.55, 0)], width=0.5)
    for q, v in ((0.02, 0.08), (-0.25, 0.09)):
        for m in (-1, 1):
            p.disc(q, m * v, 0.028, n=8)
    p.blob(both([(0.44, 0.0), (0.38, 0.08), (0.27, 0.07), (0.24, 0.0)]), fill=tint(colour, 0.7), width=0.5)


def spread(c, x, y, s, angle=0.0, colour=BROWN, light=0.45, tails=False, feather=True, spots=True):
    """A moth or a butterfly with open wings, head up."""
    p = Pen(c, x, y, s, angle)
    for m in (-1, 1):
        hind = [(0, 0.0), (0.4, -0.02), (0.42, -0.24), (0.2, -0.38), (0.04, -0.2)]
        if tails:
            hind = [(0, 0.0), (0.36, 0.0), (0.36, -0.2), (0.24, -0.3), (0.26, -0.55), (0.18, -0.56), (0.1, -0.3), (0.03, -0.18)]
        p.poly([(m * a, b) for a, b in hind], fill=tint(colour, min(light + 0.2, 0.9)), width=0.6)
        p.poly([(m * a, b) for a, b in [(0, 0.14), (0.3, 0.34), (0.58, 0.42), (0.6, 0.3), (0.42, 0.0), (0, -0.04)]], fill=tint(colour, light), width=0.6)
        if spots:
            p.disc(m * 0.36, 0.2, 0.045, fill="white", color="ink")
        p.line([(m * 0.02, 0.2), (m * 0.09, 0.34), (m * 0.17, 0.42)], width=0.5)
        if feather:
            for u in (0.3, 0.6, 0.9):
                a, b = 0.02 + 0.15 * u, 0.2 + 0.22 * u
                p.line([(m * a, b), (m * (a + 0.05), b - 0.02)], width=0.4)
    body = "ink" if colour != BROWN else tint(colour, 0.0)
    p.poly(ellipse(0.055, 0.24, x=0, y=-0.05), fill=body, color=None)
    p.disc(0, 0.19, 0.055, fill=body)


def beetle(c, x, y, s, angle=0.0, colour=GREEN, light=0.25, width=0.6):
    """A beetle from above: hard wing covers that meet in a line."""
    p = Pen(c, x, y, s, angle)
    p.legs((-0.18, 0.02, 0.2), reach=0.42, start=0.1, width=width)
    for m in (-1, 1):
        p.line([(0.42, 0.04 * m), (0.52, 0.12 * m), (0.6, 0.1 * m)], width=width)
    p.disc(0.4, 0, 0.1, fill=tint("ink", 0.2), color="ink")
    p.blob(both([(0.36, 0.0), (0.34, 0.14), (0.2, 0.2), (0.12, 0.18), (0.12, 0.0)]), fill=tint(colour, light), width=width)
    p.blob(both([(0.14, 0.0), (0.12, 0.18), (-0.1, 0.27), (-0.34, 0.2), (-0.48, 0.0)]), fill=tint(colour, light), width=width)
    p.line([(0.13, 0), (-0.47, 0)], width=width)


def fly(c, x, y, s, angle=0.0, width=0.6, fill=None):
    """A fly from above: one pair of clear wings and large eyes."""
    p = Pen(c, x, y, s, angle)
    p.legs((-0.05, 0.1, 0.22), reach=0.38, width=width)
    p.poly(ellipse(0.26, 0.13, x=-0.2), fill=fill or tint("ink", 0.45), width=width)
    p.poly(ellipse(0.17, 0.13, x=0.14), fill=fill or tint("ink", 0.3), width=width)
    for m in (-1, 1):
        p.poly([(0.16, 0.06 * m), (-0.12, 0.3 * m), (-0.42, 0.32 * m), (-0.46, 0.2 * m), (-0.1, 0.06 * m)], fill=tint(BLUE, 0.8), width=width)
        p.disc(0.36, 0.06 * m, 0.075, fill=tint("rna", 0.1), color="ink", width=width)


def wasp(c, x, y, s, angle=0.0, colour=RED):
    """A wasp from above: a thin waist and two pairs of wings."""
    p = Pen(c, x, y, s, angle)
    p.legs((0.05, 0.14, 0.22), reach=0.32)
    p.blob(both([(-0.04, 0.0), (-0.12, 0.09), (-0.28, 0.12), (-0.45, 0.07), (-0.6, 0.0)]), fill=tint(colour, 0.35))
    for q, v in ((-0.18, 0.1), (-0.3, 0.11), (-0.42, 0.07)):
        p.line([(q, v), (q, -v)], width=1.4)
    p.poly(ellipse(0.15, 0.11, x=0.13), fill="ink", color=None)
    p.line([(0, 0), (-0.06, 0)], width=1.2)
    p.disc(0.36, 0, 0.09, fill="ink")
    for m in (-1, 1):
        p.poly([(0.16, 0.08 * m), (-0.1, 0.4 * m), (-0.36, 0.46 * m), (-0.36, 0.34 * m), (0.06, 0.08 * m)], fill=tint(BLUE, 0.8), width=0.5)
        p.poly([(0.04, 0.08 * m), (-0.2, 0.26 * m), (-0.38, 0.28 * m), (-0.32, 0.18 * m)], fill=tint(BLUE, 0.8), width=0.5)
        p.line([(0.42, 0.05 * m), (0.55, 0.16 * m), (0.7, 0.18 * m)], width=0.5)


def bug(c, x, y, s, angle=0.0, colour=GREEN):
    """A shield bug from above."""
    p = Pen(c, x, y, s, angle)
    p.legs((-0.12, 0.05, 0.2), reach=0.42, start=0.12)
    p.poly(both([(0.42, 0.0), (0.4, 0.07), (0.26, 0.12), (0.18, 0.3), (0.05, 0.27), (-0.25, 0.22), (-0.42, 0.0)]), fill=tint(colour, 0.55), width=0.8)
    p.poly([(0.1, 0.2), (0.1, -0.2), (-0.2, 0.0)], fill=tint(colour, 0.25), width=0.6)
    for m in (-1, 1):
        p.line([(0.4, 0.05 * m), (0.52, 0.15 * m), (0.66, 0.16 * m)], width=0.5)


def spider(c, x, y, s, angle=0.0, width=0.6):
    """A spider from above: eight legs and two parts."""
    p = Pen(c, x, y, s, angle)
    for a, r in ((28, 0.55), (65, 0.45), (108, 0.45), (148, 0.58)):
        for m in (-1, 1):
            t = np.radians(a * m)
            p.line([(0.1, 0), (0.1 + 0.55 * r * np.cos(t) + 0.02, 0.75 * r * np.sin(t)), (0.1 + r * np.cos(t), r * np.sin(t))], width=width)
    p.poly(ellipse(0.24, 0.19, x=-0.2), fill=tint(BROWN, 0.2), width=width)
    p.poly(ellipse(0.13, 0.11, x=0.13), fill=tint(BROWN, 0.0), width=width)


# --- other animals ----------------------------------------------------------------------------------------------------

PATTERNS = ("plain", "rings", "spots", "stripe")


def caterpillar(c, x, y, s, pattern="plain", angle=0.0):
    """A caterpillar from the side, with one of four patterns."""
    p = Pen(c, x, y, s, angle)
    for q in (0.3, 0.24, 0.18, -0.02, -0.1, -0.18, -0.38):
        p.line([(q, -0.08), (q, -0.17)], width=1.0)
    p.blob([(0.42, 0.0), (0.38, 0.12), (0.0, 0.13), (-0.38, 0.11), (-0.46, 0.0), (-0.38, -0.11), (0.0, -0.12), (0.38, -0.11)],
           fill=tint(BROWN, 0.7), width=0.7)
    p.disc(0.44, 0, 0.1, fill="ink")
    if pattern == "rings":
        for q in (-0.32, -0.18, -0.04, 0.1, 0.24):
            p.line([(q, 0.11), (q, -0.1)], width=1.6)
    if pattern == "spots":
        for q in (-0.32, -0.18, -0.04, 0.1, 0.24):
            p.disc(q, 0.01, 0.04, n=10)
    if pattern == "stripe":
        p.line([(-0.42, 0.01), (0.34, 0.01)], width=2.0)


def mussel(c, x, y, s, angle=0.0, colour=BROWN):
    """A swan mussel from the side with its growth lines."""
    p = Pen(c, x, y, s, angle)
    edge = np.array([(-0.5, 0.04), (-0.38, 0.2), (-0.1, 0.27), (0.25, 0.22), (0.55, 0.0), (0.3, -0.2), (-0.08, -0.25), (-0.4, -0.16)])
    hinge = np.array((-0.2, 0.2))
    p.blob(edge, fill=tint(colour, 0.45), width=0.9)
    for k in (0.78, 0.55, 0.32):
        p.blob(hinge + k * (edge - hinge), fill=None, width=0.5)


def fish(c, x, y, s, angle=0.0, fill="accent", width=0.6):
    p = Pen(c, x, y, s, angle)
    p.poly([(-0.25, 0.0), (-0.5, 0.18), (-0.44, 0.0), (-0.5, -0.18)], fill=fill, width=width)
    p.blob([(0.46, 0.0), (0.25, 0.17), (-0.05, 0.17), (-0.32, 0.0), (-0.05, -0.17), (0.25, -0.17)], fill=fill, width=width)
    p.disc(0.28, 0.04, 0.035, fill="white")


def snail(c, x, y, s, width=0.6):
    p = Pen(c, x, y, s)
    p.blob([(0.5, -0.05), (0.42, -0.2), (-0.1, -0.26), (-0.52, -0.26), (-0.1, -0.14), (0.3, -0.02), (0.38, 0.06)], fill=tint(RED, 0.6), width=width)
    p.line([(0.42, 0.02), (0.5, 0.2)], width=width)
    p.disc(-0.05, 0.05, 0.26, fill=tint(RED, 0.3), color="ink", width=width, n=24)
    t = np.linspace(0, 4 * np.pi, 40)
    r = 0.25 * (1 - t / (4.3 * np.pi))
    p.line(np.stack([-0.05 + r * np.cos(t), 0.05 + r * np.sin(t)], axis=1), width=width)


def worm(c, x, y, s, width=1.4):
    t = np.linspace(-0.45, 0.45, 24)
    c.path(at(np.stack([t, 0.16 * np.sin(2 * np.pi * t / 0.62)], axis=1), x, y, s), color=tint(PLUM, 0.0), width=width)


# --- things -----------------------------------------------------------------------------------------------------------

def tree(c, x, y, s):
    """A tree of the rainforest, its foot at (x, y)."""
    p = Pen(c, x, y, s)
    p.poly([(-0.06, 0), (0.06, 0), (0.035, 0.5), (-0.035, 0.5)], fill=tint(BROWN, 0.3), width=0.6)
    for a, b, r in ((-0.22, 0.6, 0.18), (0.22, 0.6, 0.18), (0, 0.72, 0.22), (0.0, 0.54, 0.16)):
        p.disc(a, b, r, fill=tint(GREEN, 0.45), n=22)


def tag(c, x, y, long, high, words, to=None, **kw):
    """A paper label with its thread to the point `to`."""
    if to is not None:
        c.segment((x - long / 2, y), to, color="ink", width=0.5)
    c.rounded_rect(x - long / 2, y - high / 2, x + long / 2, y + high / 2, 0.03, color="ink", width=0.7, fill="white")
    if words:
        c.text((x, y), "\\strut " + words, **kw)


def bag(c, x, y, s):
    """A cloth bag that stands, its foot at (x, y)."""
    p = Pen(c, x, y, s)
    p.blob([(-0.3, 0.0), (-0.42, 0.25), (-0.3, 0.55), (-0.13, 0.7), (0.13, 0.7), (0.3, 0.55), (0.42, 0.25), (0.3, 0.0)], fill=tint(BROWN, 0.55), width=0.9)
    p.poly([(-0.13, 0.7), (-0.24, 0.9), (-0.08, 0.86), (0.0, 0.93), (0.1, 0.86), (0.24, 0.9), (0.13, 0.7)], fill=tint(BROWN, 0.45), width=0.8)
    p.line([(-0.15, 0.7), (0.15, 0.7)], width=1.8)


SIGNS = 12
_HUES = ("dna", "rna", "plastid", "signal", "membrane", "water")


def bead(c, x, y, r, k):
    """The bead of the colour number k: a tint and a sign, so that no two depend on the colour by itself."""
    c.circle((x, y), r, color="ink", width=0.6, fill=tint(_HUES[k % 6], 0.55 if k < 6 else 0.8), n=20)
    a = 0.55 * r
    marks = [[], [[(-a, 0), (a, 0)]], [[(0, -a), (0, a)]], [[(-a, 0), (a, 0)], [(0, -a), (0, a)]], [[(-a, -a), (a, a)]], [[(-a, a), (a, -a)]],
             [[(-a, -a), (a, a)], [(-a, a), (a, -a)]], "dot", "ring", [[(-a, -0.6 * a), (a, -0.6 * a), (0, a), (-a, -0.6 * a)]],
             [[(-a, -a / 2), (a, -a / 2)], [(-a, a / 2), (a, a / 2)]], [[(-a * 0.8, -a * 0.8), (a * 0.8, -a * 0.8), (a * 0.8, a * 0.8), (-a * 0.8, a * 0.8), (-a * 0.8, -a * 0.8)]]][k]
    if marks == "dot":
        c.circle((x, y), 0.35 * r, color=None, fill="ink", n=12)
    elif marks == "ring":
        c.circle((x, y), 0.5 * r, color="ink", width=0.8, fill=None, n=16)
    else:
        for m in marks:
            c.path([(x + p, y + q) for p, q in m], color="ink", width=0.8)
