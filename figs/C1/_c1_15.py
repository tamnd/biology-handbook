"""Shared helpers for the figures of C1, chapter 15, Cells that die, and cells that do not stop. The drawings are
schematic and our own; no figure of a paper is copied. All lengths are in inches.

One colour keeps one meaning across the chapter: the green of living cytoplasm, the blue of DNA, the magenta of the
order to die and of cells that die, the sand colour of a cell that eats. The rust-red accent marks the one key thing.
Two looks stay apart in every figure. Ordered death is a cell that shrinks and breaks into round sealed parcels. Death
by injury is a cell that swells and bursts, with a torn membrane and its contents outside.
"""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape

CODE = "C1"

TEXT_BLOCK = 5.35       # inches, the width of the text block (docs/figures.md)
MEMBRANE = "membrane"   # the skin of the cell
CYTO = "plastid"        # living cytoplasm, a cell that is alive
DNA = "dna"             # the DNA inside the cell
DEATH = "signal"        # the order to die, and cells that die
CLEAR = "rna"           # a cell that eats the parcels
KEY = "accent"          # the one key thing of a figure
SKIN = tint(CYTO, 0.86)

# The digits of a limb: angle from upright, length, width. The middle digit of the hand has the length 1.
LIMB = {"hand": ((58, 0.80, 0.19), (25, 0.95, 0.17), (4, 1.0, 0.17), (-16, 0.96, 0.17), (-38, 0.80, 0.15)),
        "duck": ((40, 0.97, 0.13), (0, 1.05, 0.13), (-40, 0.97, 0.13))}


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lead(c, p, q):
    """A thin grey line from the words at `p` to the part at `q`."""
    c.segment(p, q, color="muted", width=0.5)


def nucleus(c, at, r, name="n", k=0.55):
    c.spline(shape.place(shape.blob(r, r, 0.06, shape.rng(name)), at), color=DNA, width=0.7, closed=True,
             fill=tint(DNA, k))


def alive(c, at, r, name="cell", core=True, color=CYTO, k=0.8, width=0.9):
    """A living cell, nearly round, with its nucleus."""
    c.spline(shape.place(shape.blob(r, r, 0.035, shape.rng("alive", name)), at), color=MEMBRANE, width=width,
             closed=True, fill=tint(color, k))
    if core:
        nucleus(c, at, 0.42 * r, name)


def blebbing(c, at, r, name="bleb", blebs=8):
    """A cell part way through ordered death: shrunk, with round blebs on its skin and dense DNA. Still sealed."""
    rs = shape.rng("blebbing", name)
    parts = [shape.place(shape.blob(0.78 * r), at)]
    for t in np.linspace(0, 2 * math.pi, blebs, endpoint=False) + rs.uniform(-0.12, 0.12, blebs):
        parts.append(shape.place(shape.blob(r * rs.uniform(0.21, 0.32)), np.add(at, 0.8 * r * np.array([math.cos(t), math.sin(t)]))))
    c.polygon(shape.union(parts, r / 30, blend=1.2), color=MEMBRANE, width=0.9, fill=tint(CYTO, 0.72))
    nucleus(c, at, 0.34 * r, name, 0.25)


def parcels(c, at, r, name="parcels", n=6, core=True):
    """Ordered death done: the cell broken into small round sealed parcels, some with a piece of dense DNA."""
    rs = shape.rng("parcels", name)
    for i in range(n):
        t = 2 * math.pi * i / (n - 1) + 0.4
        far = 0.0 if i == n - 1 else 0.68 * r
        p = np.add(at, far * np.array([math.cos(t), math.sin(t)]))
        s = r * rs.uniform(0.25, 0.31)
        c.circle(tuple(p), s, fill=tint(CYTO, 0.72), color=MEMBRANE, width=0.8)
        if core and i % 2:
            c.circle(tuple(p), 0.42 * s, fill=tint(DNA, 0.25), color=DNA, width=0.5)


def eater(c, at, r, name="eater"):
    """A neighbour that has eaten the parcels: they lie in a pocket inside it, beside its own nucleus."""
    c.spline(shape.place(shape.blob(r, 0.92 * r, 0.05, shape.rng("eater", name)), at), color=MEMBRANE, width=0.9,
             closed=True, fill=tint(CLEAR, 0.8))
    nucleus(c, (at[0] - 0.52 * r, at[1] + 0.32 * r), 0.3 * r, name)
    pocket = (at[0] + 0.24 * r, at[1] - 0.14 * r)
    c.circle(pocket, 0.52 * r, fill="white", color=MEMBRANE, width=0.6)
    parcels(c, pocket, 0.46 * r, name, core=False)


def burst(c, at, r, name="burst"):
    """Death by injury: a swollen cell with a torn membrane, its contents spilled into the tissue."""
    rs = shape.rng("burst", name)
    ring = shape.spline(shape.blob(r, r, 0.07, rs), closed=True)
    turn = np.degrees(np.arctan2(ring[:, 1], ring[:, 0])) % 360
    c.polygon(shape.place(ring, at), color=None, fill=tint(CYTO, 0.9))
    gaps = ((10, 52), (128, 168), (238, 276))
    for (_, a), (b, _) in zip(gaps, gaps[1:] + ((370, 0),), strict=True):
        i = np.nonzero((turn > a) & (turn < b))[0]
        i = i[np.argsort(turn[i])]
        arc = ring[i]
        arc = np.vstack([arc[0] * 1.13, arc, arc[-1] * 1.12])      # the torn ends curl out
        c.spline(shape.place(arc, at), color=MEMBRANE, width=1.1)
    nucleus(c, (at[0] - 0.1 * r, at[1] - 0.05 * r), 0.36 * r, name, 0.7)
    for a, b in gaps:
        for _ in range(9):
            t, far = math.radians(rs.uniform(a - 4, b + 4)), rs.uniform(0.72, 1.42)
            c.circle((at[0] + far * r * math.cos(t), at[1] + far * r * math.sin(t)), r * rs.uniform(0.03, 0.055),
                     color=MEMBRANE, width=0.4, fill=tint(CYTO, 0.4))
        t = math.radians((a + b) / 2)
        p = (at[0] + 1.02 * r * math.cos(t), at[1] + 1.02 * r * math.sin(t))
        c.polygon(shape.place(shape.capsule(0.34 * r, 0.15 * r), p, math.degrees(t) + 25), color="energy", width=0.5,
                  fill=tint("energy", 0.7))


def _turn(a):
    """The unit vector at the angle a (degrees) to the left of upright."""
    return np.array([-math.sin(math.radians(a)), math.cos(math.radians(a))])


def limb(c, at, s, web=0.0, kind="hand", band=None, rays=False):
    """A hand or a duck's foot, with the wrist below and the digits up. `s` is the length of the middle digit from the
    middle of the palm at `at`. web: how far up the digits the tissue between them reaches, 0 to 1. band: the colour of
    the tissue between the digits, drawn as cells. rays: the digits inside a flat plate, drawn faint."""
    digits, foot = LIMB[kind], kind == "duck"
    palm = shape.blob(0.2, 0.2) if foot else shape.blob(0.42, 0.40, power=2.5)
    stalk = shape.tube([(0, 0), (0, -0.82)], 0.24 if foot else 0.52)
    parts = [palm, stalk]
    for a, far, wide in digits:
        d = _turn(a)
        parts.append(shape.tube([0.1 * d, (far - wide / 2) * d], wide))
    if web:
        for (a, far, wa), (b, far2, wb) in zip(digits, digits[1:], strict=False):
            sag = 0.8 if foot else 1.03 if web > 0.95 else 0.86
            t = np.linspace(0, 1, 9)
            edge = [_turn(a + (b - a) * u) * web * (far + (far2 - far) * u) * (1 - (1 - sag) * math.sin(math.pi * u)) for u in t]
            parts.append(np.vstack([[0, 0], edge]))
    out = shape.union([np.asarray(q) for q in parts], 0.02, blend=1.6, step=0.03)
    out = out[out[:, 1] > -0.72] if foot else out[out[:, 1] > -0.66]
    start = int(np.argmax(np.hypot(*np.diff(np.vstack([out, out[:1]]), axis=0).T)))
    out = np.roll(out, -(start + 1), axis=0)        # the outline is open at the wrist
    c.polygon(shape.place(out, at, 0, s), color=None, fill=SKIN)
    if band:
        for (a, far, wa), (b, far2, wb) in zip(digits, digits[1:], strict=False):
            top, low = 0.9 * web * min(far, far2) * (0.92 if foot else 1.0), 0.3 if foot else 0.46
            rad = np.linspace(low, top, 8)
            left = [_turn(a - math.degrees(math.asin((wa / 4 + 0.03) / r))) * r for r in rad]
            right = [_turn(b + math.degrees(math.asin((wb / 4 + 0.03) / r))) * r for r in rad]
            patch = np.vstack([left, right[::-1]])
            c.polygon(shape.place(patch, at, 0, s), color=band, width=0.6, fill=tint(band, 0.55))
            step = 0.085
            grid = [(x + (step / 2 if j % 2 else 0), y) for j, y in enumerate(np.arange(0, 1.1, step * 0.87))
                    for x in np.arange(-0.9, 0.9, step)]
            grid = np.array(grid)
            for p in grid[shape.inside(patch, grid)]:
                c.point(tuple(shape.place(p, at, 0, s)), color=band, r=0.75)
    if rays:
        for a, far, wide in digits:
            d = _turn(a)
            c.polygon(shape.place(shape.tube([0.42 * d, (far - 0.13) * d], wide * 0.5), at, 0, s), color="muted", width=0.4,
                      fill=tint("muted", 0.8))
    c.spline(shape.place(out, at, 0, s), color=MEMBRANE, width=1.0)
    if foot and not rays:
        for a, far, wide in digits:
            d, n = _turn(a), _turn(a + 90)
            c.polygon([tuple(shape.place(q, at, 0, s)) for q in ((far - 0.02) * d + 0.04 * n, (far + 0.1) * d, (far - 0.02) * d - 0.04 * n)],
                      color=MEMBRANE, width=0.5, fill=MEMBRANE)


def scale(c, pivot, half, tilt=0.0, color="ink", high=0.42, drop=0.42, pan=0.3):
    """A pair of scales: a stand, a beam that goes down on the left by `tilt` degrees, and two pans on strings. Gives
    the middle of the floor of the left and of the right pan."""
    x, y = pivot
    c.polygon([(x - 0.16, y - high), (x + 0.16, y - high), (x, y)], fill=tint("muted", 0.8), color=color, width=0.8)
    d = np.array([math.cos(math.radians(tilt)), math.sin(math.radians(tilt))])
    floor = []
    for sign in (-1, 1):
        e = np.array(pivot) + sign * half * d
        for side in (-1, 1):
            c.segment(tuple(e), (e[0] + side * pan, e[1] - drop), color=color, width=0.5)
        t = np.linspace(-1, 1, 15)
        c.spline([(e[0] + pan * u, e[1] - drop - 0.09 * (1 - u * u)) for u in t], color=color, width=1.1)
        floor.append((e[0], e[1] - drop - 0.09))
    c.segment(tuple(np.array(pivot) - half * d), tuple(np.array(pivot) + half * d), color=color, width=1.8)
    c.point(pivot, color=color, r=1.6)
    return floor
