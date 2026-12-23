"""Helpers shared by the figures of F2, Chapter 6, "Water"."""

import math

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

WATER = "water"            # the blue of the biology kit, for water
OIL = "membrane"           # the ochre of the biology kit, for oily things


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def water_molecule(c, at, r=0.16, angle=90.0, color=WATER, charges=False):
    """A bent water molecule: one oxygen and two hydrogen atoms, the oxygen pointing in the `angle` direction
    (degrees). Returns the two hydrogen centres. With charges=True, marks the oxygen minus and the hydrogen plus."""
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
    for (hx, hy) in hs:
        c.segment((ox, oy), (hx, hy), color=color, width=1.0)
    c.circle((ox, oy), r, fill=tint(color, 0.3), color=color, width=0.6)
    for (hx, hy) in hs:
        c.circle((hx, hy), r * 0.6, fill=tint(color, 0.6), color=color, width=0.5)
    if charges:
        c.label((ox, oy), r"\delta^{-}", pos="center", size="scriptsize", color="ink", math=True)
        for (hx, hy) in hs:
            c.label((hx, hy), r"\delta^{+}", pos="center", size="scriptsize", color="ink", math=True)
    return hs


def ion_ball(c, centre, r, sign, color="ink", fill_k=0.82):
    """A ball for an ion, filled with a light tint, marked with its sign."""
    from bhb.figlib import tint
    c.circle(centre, r, color=color, width=0.9, fill=tint(color, fill_k))
    c.label(centre, sign, pos="center", color=color)


def bar(c, x, y0, y1, bw, fill, color="ink"):
    """A vertical bar from y0 to y1, centred on x, of width bw."""
    c.polygon([(x - bw / 2, y0), (x + bw / 2, y0), (x + bw / 2, y1), (x - bw / 2, y1)],
              fill=fill, color=color, width=0.7)
