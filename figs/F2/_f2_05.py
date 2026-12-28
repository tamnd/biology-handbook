"""Helpers shared by the figures of F2, Chapter 5, "Weak forces"."""

import math

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

WATER = "water"            # the blue of the biology kit, for water
DNA = "dna"                # the blue of the biology kit, for DNA


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def log_y(value: float, lo: float, hi: float, y0: float, y1: float) -> float:
    """The height on a logarithmic scale for a value, with lo at y0 and hi at y1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return y0 + f * (y1 - y0)


def water_molecule(c, at, r=0.16, angle=0.0, color=WATER, charges=True, minus=None, long=1.5):
    """A bent water molecule: one oxygen with a minus mark and two hydrogens with plus marks, at `at`, turned by
    `angle` degrees. r is the radius of the oxygen in the units of the canvas, long the distance from oxygen to
    hydrogen in the same radii, and minus the direction in which the minus mark stands. Returns the two hydrogen
    centres."""
    from bhb.figlib import tint
    ox, oy = at
    turn = lambda deg, d: (ox + d * math.cos(math.radians(deg)), oy + d * math.sin(math.radians(deg)))
    ways = [angle + 52, angle - 52]     # half the H-O-H angle, about 104 degrees, on each side
    hs = [turn(a, r * long) for a in ways]
    for h in hs:
        c.segment((ox, oy), h, color=color, width=1.1)
    c.circle((ox, oy), r, fill=tint(color, 0.3), color=color, width=0.6)
    for h in hs:
        c.circle(h, r * 0.62, fill=tint(color, 0.75), color=color, width=0.5)
    if charges:
        c.label(turn(angle + 180 if minus is None else minus, r + 0.12), r"\delta^{-}", pos="center")
        for h in hs:
            c.label(h, r"\delta^{+}", pos="center")
    return hs


def cage(c, at, r, n, dot=0.035):
    """The cage of n ordered waters around a drop of radius r."""
    from bhb.figlib import tint
    for k in range(n):
        a = 2 * math.pi * k / n
        c.circle((at[0] + (r + 0.07) * math.cos(a), at[1] + (r + 0.07) * math.sin(a)), dot, fill=tint(WATER, 0.45),
                 color=WATER, width=0.3)
