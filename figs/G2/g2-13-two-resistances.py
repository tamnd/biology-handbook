"""G2, Chapter 13, fig:g2-13-two-resistances (section 4), with mech:g2-13-1973. The experiment of Cohen, Chang, Boyer and Helling (1973) in six steps."""

import math

import numpy as np

from _g2_13 import CELL, KAN, STRAND, TET, arc, inch, lane, ligase, ring, rod, say, slab
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 6
W, H = 5.16, 3.55
R = 0.25


def half(c, x, y, r, a, b, gene, color):
    """An open piece: a bow of two strands with a gene as a thick part."""
    for dr, col in zip((0.025, -0.025), STRAND):
        c.path(arc(x, y, r + dr, a, b), color=col, width=1.5, layer=FILL)
    c.path(arc(x, y, r, *gene), color=color, width=4.6, layer=FILL)


def joined(c, x, y, r):
    ring(c, x, y, r, gene=[((0.66, 0.84), TET), ((0.16, 0.34), KAN)], thick=4.6)


@figure("g2-13-two-resistances", size=(W, H), panels=6, cols=3, share=False,
        alt="Six panels. a: two rings, one with a thick blue part and one with a thick orange part. b: the same as two open bows. c: one larger ring with a blue and an orange part and two teal enzymes on its seams. "
            "d: the large ring in front of a cell with rounded ends, with an arrow into it. e: a round dish with six small spots. f: a gel with three lanes: one band, another band, and both bands together.")
def plan(*panels):
    for p in panels:
        inch(p, 1.68, 1.22)
    a, b, c, d, e, f = panels
    y = 0.60
    ring(a, 0.46, y, R, gene=(0.66, 0.84), color=TET, thick=4.6)
    ring(a, 1.22, y, R, gene=(0.16, 0.34), color=KAN, thick=4.6)
    a.caption = "two plasmids"
    half(b, 0.56, y, 0.29, 0.54, 0.96, (0.66, 0.84), TET)
    half(b, 1.12, y, 0.29, 0.04, 0.46, (0.16, 0.34), KAN)
    b.caption = "both cut by EcoRI"
    joined(c, 0.84, y, 0.36)
    ligase(c, 0.84, y + 0.44, 0.75)
    ligase(c, 0.84, y - 0.44, 0.75, turn=180)
    c.caption = "joined by ligase"
    rod(d, 1.10, y, 1.02, 0.56)
    joined(d, 0.24, y + 0.30, 0.17)
    d.arrow((0.42, y + 0.18), (0.74, y + 0.02), color="ink", width=1.3)
    joined(d, 1.12, y, 0.17)
    d.caption = "into a cell"
    e.circle((0.84, y), 0.50, fill=tint("wall", 0.86), color="ink", width=1.1, layer=BACK)
    e.circle((0.84, y), 0.46, color="muted", width=0.6, layer=BACK)
    for dx, dy in ((-0.24, 0.16), (0.05, 0.28), (0.26, 0.05), (-0.08, -0.05), (0.14, -0.25), (-0.26, -0.20)):
        e.circle((0.84 + dx, y + dy), 0.052, fill="white", color="ink", width=0.7, layer=MARK)
    e.caption = "food with both drugs"
    slab(f, 0.30, 0.06, 1.38, 1.16, (0.50, 0.84, 1.18), 0.22, 1.04)
    for x, hs in ((0.50, (0.52,)), (0.84, (0.30,)), (1.18, (0.52, 0.30))):
        for h in hs:
            f.segment((x - 0.11, h), (x + 0.11, h), color=TET if h > 0.4 else KAN, width=2.4, layer=MAIN)
    f.caption = "one ring, both pieces"
