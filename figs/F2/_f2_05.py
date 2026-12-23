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


def water_molecule(c, at, r=0.16, angle=0.0, color=WATER, charges=True, dark=True):
    """A bent water molecule: one oxygen with a minus mark and two hydrogens with plus marks, at `at`, turned by
    `angle` degrees. r is the radius of the oxygen in the units of the canvas. Returns the two hydrogen centres."""
    from bhb.figlib import tint
    ox, oy = at
    a = math.radians(angle)
    half = math.radians(52)     # half the H-O-H angle, about 104 degrees
    d = r * 1.5                 # O to H distance
    hs = []
    for s in (+1, -1):
        hx = ox + d * math.cos(a + s * half)
        hy = oy + d * math.sin(a + s * half)
        hs.append((hx, hy))
    # bonds first, then atoms on top
    for (hx, hy) in hs:
        c.segment((ox, oy), (hx, hy), color=color, width=1.1)
    c.circle((ox, oy), r, fill=tint(color, 0.3), color=color, width=0.6)
    for (hx, hy) in hs:
        c.circle((hx, hy), r * 0.62, fill=tint(color, 0.6), color=color, width=0.5)
    if charges:
        c.label((ox, oy), r"\delta^{-}", pos="left", size="footnotesize", color="ink", math=True, gap=1.0)
        for (hx, hy) in hs:
            way = "right" if hx >= ox else "left"
            c.label((hx, hy), r"\delta^{+}", pos=way, size="footnotesize", color="ink", math=True, gap=1.0)
    return hs
