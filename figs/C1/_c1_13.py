"""Shared helpers for the figures of C1, chapter 13, One cell becomes two. The drawings are our own and schematic.
One colour keeps one meaning across the whole chapter, and no part is shown by its colour alone.

Colours, one meaning each:
    chromosome (its DNA): the blue of DNA;
    the one chromosome the reader follows, and the key thing of a figure: the rust-red accent;
    nuclear membrane: the brown of membranes;
    spindle fibre (a microtubule): the plum of a protein;
    pole or centrosome: orange;
    plant cell wall: olive;
    cytoplasm: a pale grey fill.
A copied chromosome is a pair of sister chromatids joined at the centromere, with a small plate (the kinetochore) on
each sister where a fibre grips. A single chromosome is one rod, and a rod that is pulled is bent, the centromere
first.
"""

import math

import numpy as np

from _c1_kit import Part
from bhb.figlib import tint
from bhb.figlib.bio import shape

CODE = "C1"

CHROMO = "dna"         # a chromosome and its DNA
FOLLOW = "accent"      # the one chromosome the reader follows; the key thing of a figure
ENVELOPE = "membrane"  # the nuclear membrane
SPINDLE = "protein"    # a spindle fibre, a microtubule
POLE = "rna"           # a pole or centrosome
WALL = "wall"          # a plant cell wall
CELL = tint("muted", 0.86)       # the cytoplasm
NUCLEUS = tint(ENVELOPE, 0.86)   # the inside of the nucleus

# The HeLa cell cycle, in hours (milo2015). The phases sum to the whole cycle.
G1, S, G2, M = 11.0, 8.0, 4.0, 1.0
TOTAL = 24.0
assert G1 + S + G2 + M == TOTAL

# The four chromosomes of the cell of the chapter: length in cell radii, colour, and the height of each on the plate.
SET = ((0.52, CHROMO, 0.52), (0.44, FOLLOW, 0.0), (0.34, CHROMO, -0.43), (0.24, CHROMO, -0.76))


def lead(c, p, q):
    """A thin grey line from the words at `p` to the part at `q`."""
    c.segment(p, q, color="muted", width=0.5)


def chromatid(c, line, wide, color, width=0.6):
    """One chromatid along a line: a rod with round ends."""
    c.polygon(shape.tube(shape.spline(np.asarray(line, float)), wide), fill=tint(color, 0.35), color=color,
              width=width)


def pair(c, at, long, angle=0.0, color=CHROMO, wide=0.085, part=0.0, open=0.07, plate=False):
    """A copied chromosome with its long axis upright: two sister chromatids that touch at the centromere and part a
    little toward the ends. `part` bows the two centromeres away from each other, as under tension."""
    h = long / 2
    for s in (-1, 1):
        line = [(s * (wide * 0.5 + open * abs(t) ** 1.4 + part * math.exp(-(t * 3) ** 2)), t * h)
                for t in np.linspace(-1, 1, 9)]
        chromatid(c, shape.place(line, at, angle), wide, color)
    if plate:
        for s in (-1, 1):
            x = s * (wide + part + 0.02)
            q = shape.place([(x, -0.045), (x, 0.045)], at, angle)
            c.segment(q[0], q[1], color="ink", width=1.8)


def vee(c, at, long, way, color=CHROMO, wide=0.085, plate=False, bend=0.8):
    """One sister that is pulled toward `way` (-1 left, 1 right): bent, with the centromere at `at` in front."""
    h = long / 2
    x, y = at
    line = [(x - way * h * bend * abs(t) ** 1.2, y + h * 0.8 * t) for t in np.linspace(-1, 1, 9)]
    chromatid(c, line, wide, color)
    if plate:
        u = x + way * (wide / 2 + 0.02)
        c.segment((u, y - 0.045), (u, y + 0.045), color="ink", width=1.8)


def pole(c, at, reach=0.17, r=0.05, width=0.7):
    """A pole of an animal cell: a centrosome with short fibres all round."""
    x, y = at
    for a in range(0, 360, 30):
        u = np.array([math.cos(math.radians(a + 15)), math.sin(math.radians(a + 15))])
        c.segment((x + r * u[0], y + r * u[1]), (x + reach * u[0], y + reach * u[1]), color=SPINDLE, width=width * 0.7)
    c.circle(at, r, color=POLE, width=0.9, fill=tint(POLE, 0.35))


def fibre(c, p, q, width=0.7, **kw):
    """A spindle fibre, a straight fine line."""
    c.segment(p, q, color=SPINDLE, width=width, **kw)


def strands(c, at, r, colors, name, width=0.7):
    """Loose threads of DNA inside a nucleus of the radius r."""
    rs = shape.rng(name)
    ring = shape.blob(r * 0.86, rough=0.0)
    for k, col in enumerate(colors):
        a = 2 * math.pi * k / len(colors)
        p = shape.thread(ring, rs, r * 4.2, r * 0.13, turn=0.8, start=(0.4 * r * math.cos(a), 0.4 * r * math.sin(a)))
        c.spline(p + np.asarray(at), color=col, width=width)


def nucleus(c, at, r, dash="solid", width=1.1, fill=NUCLEUS):
    c.circle(at, r, color=ENVELOPE, width=width, dash=dash, fill=fill)


def outline(long=1.0, high=1.0, pinch=0.0):
    """The outline of a cell with the half axes long and high, pinched at the middle by the share `pinch`."""
    t = np.linspace(0, 2 * np.pi, 140, endpoint=False)
    x = long * np.cos(t)
    return np.stack([x, high * np.sin(t) * (1 - pinch * np.exp(-(x / 0.3) ** 2))], axis=1)


def stage(c, at, r, name, chromosomes=SET, fill=CELL, dark=None, width=1.3):
    """An animal cell of the radius r at one stage of its division, the poles at the left and the right: inter, pro,
    prometa, meta, ana, late, telo or two. `dark` gives all chromosomes one colour."""
    d = Part(c, at, r)
    items = [(long, dark or col, y) for long, col, y in chromosomes]
    many = len(items) > 4
    wide = 0.06 if many else 0.085
    left, right = (-0.76, 0.0), (0.76, 0.0)

    def skin(pts):
        d.polygon(pts, fill=fill, color="ink", width=width)
    if name == "inter":
        skin(outline())
        nucleus(d, (0, 0), 0.52)
        strands(d, (0, 0), 0.52, [col for _, col, _ in items], "loose")
        pole(d, (0.68, 0.16), reach=0.13)
    elif name == "pro":
        skin(outline())
        nucleus(d, (0, 0), 0.55, dash="dashed" if many else "solid")
        rs = shape.rng("pro")
        for k, (long, col, _) in enumerate(items):
            if many:
                a, q = 2.4 * k, 0.44 * math.sqrt((k + 0.3) / len(items))
                p = (q * math.cos(a), q * math.sin(a))
            else:
                p = ((-0.26, 0.08), (0.12, 0.17), (-0.06, -0.33), (0.31, -0.13))[k]
            pair(d, p, long * (0.8 if not many else 0.8), rs.uniform(-60, 60) if many else (14, -24, 78, -12)[k], col, wide, open=0.04)
        pole(d, (-0.76, 0.1))
        pole(d, (0.76, -0.1))
    elif name == "prometa":
        skin(outline())
        spots = ((-0.06, 0.42), (0.2, 0.0), (-0.25, -0.2), (0.12, -0.5))
        turn = (28, -22, -38, 30)
        for a, b in ((20, 62), (110, 150), (205, 240), (290, 335)):
            d.spline([(0.66 * math.cos(math.radians(t)), 0.66 * math.sin(math.radians(t))) for t in np.linspace(a, b, 8)],
                     color=ENVELOPE, width=1.0)
        for k, (x, y) in enumerate(spots):
            fibre(d, left, (x - 0.08, y)) if k != 3 else fibre(d, left, (x - 0.35, y + 0.1))
            fibre(d, right, (x + 0.08, y)) if k != 2 else fibre(d, right, (x + 0.45, y - 0.1))
        for (long, col, _), p, a in zip(items, spots, turn):
            pair(d, p, long, a, col, wide, plate=True)
        pole(d, left)
        pole(d, right)
    elif name == "meta":
        skin(outline())
        for s, p in ((-1, left), (1, right)):
            for long, _, y in items:
                fibre(d, p, (s * (wide + 0.02), y))
        for long, col, y in items:
            pair(d, (0, y), long, 0, col, wide, plate=not many, open=0.06 if not many else 0.03)
        pole(d, left)
        pole(d, right)
    elif name in ("ana", "late"):
        e, x0 = (0.0, 0.3) if name == "ana" else (0.14, 0.56)
        skin(outline(1 + e, 1 - 0.8 * e, 0.0 if name == "ana" else 0.16))
        q = 0.8 + e
        for s in (-1, 1):
            for long, col, y in items:
                v = y * (0.86 if name == "ana" else 0.6)
                fibre(d, (s * q, 0), (s * x0, v))
                if many:
                    vee(d, (s * x0, v), long, s, col, wide)
                else:
                    vee(d, (s * x0, v), long, s, col, wide, plate=True)
            pole(d, (s * q, 0), reach=0.14)
    elif name == "telo":
        skin(outline(1.2, 0.84, 0.34))
        for s in (-1, 1):
            nucleus(d, (s * 0.62, 0), 0.38)
            for k, (long, col, _) in enumerate(items):
                p = (s * 0.62 + (-0.12, 0.1, -0.12, 0.13)[k % 4], (0.12, 0.08, -0.16, -0.18)[k % 4]) if not many else \
                    (s * 0.62 + 0.24 * math.cos(2.4 * k) * math.sqrt(k / len(items)),
                     0.24 * math.sin(2.4 * k) * math.sqrt(k / len(items)))
                h = long * 0.36
                a = math.radians((70, 110, 20, 150, 50, 95)[k % 6])
                u = np.array([math.cos(a), math.sin(a)]) * h
                chromatid(d, [np.array(p) - u, np.array(p) + (0.02, 0.02), np.array(p) + u], wide * 0.9, col)
    elif name == "two":
        for s in (-1, 1):
            m = (s * 0.68, 0)
            d.circle(m, 0.66, color="ink", width=width, fill=fill)
            nucleus(d, m, 0.36)
            strands(d, m, 0.36, [col for _, col, _ in items], f"new{s}")


def phase_arcs():
    """The four phases as arcs on the clock, clockwise from the top, sized by time. Each entry is
    (name, low, high, mid) in degrees, where [low, high] is the arc and mid is its middle for a label."""
    out, high = [], 90.0
    for name, hours in (("G1", G1), ("S", S), ("G2", G2), ("M", M)):
        low = high - hours / TOTAL * 360.0
        out.append((name, low, high, (low + high) / 2.0))
        high = low
    return out


def polar(center, r, deg):
    """The point at radius r and angle deg from center."""
    return center[0] + r * math.cos(math.radians(deg)), center[1] + r * math.sin(math.radians(deg))


def arc_line(center, r, low, high, n=60):
    return [polar(center, r, a) for a in np.linspace(low, high, n)]


PHASE = {"G1": tint("muted", 0.7), "S": tint(CHROMO, 0.6), "G2": tint("muted", 0.5), "M": tint(FOLLOW, 0.5)}


def ring_wedge(c, center, r_in, r_out, low, high, fill):
    """A filled piece of the ring between the radii r_in and r_out, from low to high degrees."""
    c.polygon(arc_line(center, r_out, low, high) + arc_line(center, r_in, high, low), fill=fill, color="ink",
              width=0.8)


def gate(c, at, r=0.085):
    """The stop sign of a checkpoint."""
    c.polygon([polar(at, r, 22.5 + 45 * k) for k in range(8)], fill=FOLLOW, color=FOLLOW, width=0.8)
    c.segment((at[0] - r * 0.55, at[1]), (at[0] + r * 0.55, at[1]), color="white", width=1.4)
