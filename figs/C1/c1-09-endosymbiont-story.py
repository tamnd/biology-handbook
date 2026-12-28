"""C1, Chapter 9, fig:endosymbiont-story (04-once-free-bacteria.md). Two rows of three frames, read left to right. The
top row makes a mitochondrion: a large cell meets a rod-shaped bacterium, wraps it in a pouch of its own membrane, and
the bacterium becomes a lodger with two skins and its own DNA ring. The bottom row makes a chloroplast the same way
out of a green cyanobacterium. The double skin comes from the swallowing; the inner skin is the lodger's own. Not to
scale."""

import numpy as np

from bhb.figlib import figure, tint
from _c1_kit import inches, lines
from _c1_09 import DNA, FLOW, INNER, OUTER, chloroplast, dna_ring, green_rod, lead, mito, rod, turns_in


def host(c, at, r=0.47, pocket=False):
    """The large cell: one skin round its own fluid. With a pocket, the skin runs inwards round the guest."""
    x, y = at
    if pocket:
        a = np.radians(np.linspace(17, 343, 60))
        rim = [(x + r * np.cos(t), y + r * np.sin(t)) for t in a]
        lip = [(x + 0.36, y - 0.12), (x + 0.24, y - 0.13), (x + 0.02, y - 0.14), (x - 0.13, y - 0.1), (x - 0.17, y), (x - 0.13, y + 0.1),
               (x + 0.02, y + 0.14), (x + 0.24, y + 0.13), (x + 0.36, y + 0.12)]
        c.spline(rim + lip, closed=True, fill=tint("muted", 0.9), color=OUTER, width=1.6)
    else:
        c.circle(at, r, fill=tint("muted", 0.9), color=OUTER, width=1.6)


def guest(c, at, green, skins=1):
    if skins == 2:
        rod(c, at, 0.5, 0.29, color=OUTER, fill=tint(OUTER, 0.85), width=1.6)
        at_, long, wide = at, 0.4, 0.19
    else:
        at_, long, wide = at, 0.34, 0.16
    if green:
        green_rod(c, at_, long, wide, color=INNER, width=1.3)
    else:
        rod(c, at_, long, wide, fill=tint(INNER, 0.85), width=1.3)
    if skins == 2:
        dna_ring(c, at_, 0.05, width=0.8)


@figure("c1-09-endosymbiont-story", size=(5.2, 3.3),
        alt="Two rows, each with three frames. The top row: a large cell meets a small rod-shaped bacterium; the "
            "large cell wraps the bacterium in a pouch of its own membrane; the bacterium now sits inside with two "
            "skins and becomes a mitochondrion. The bottom row: a cell that already has a mitochondrion meets a green "
            "cyanobacterium; it wraps it the same way; the green bacterium becomes a chloroplast. Each final body "
            "keeps a small DNA ring inside.")
def endosymbiont_story(c):
    inches(c, 5.2, 3.3)
    xs = (0.52, 2.12, 3.54)
    for x, words in ((0.8, "1  meet"), (2.12, "2  wrap"), (3.54, "3  become")):
        c.text((x, 3.0), words, pos="center", color="accent")
    for y, green in ((2.3, False), (0.95, True)):
        host(c, (xs[0], y))
        guest(c, (1.26, y), green)
        c.arrow((1.49, y), (1.62, y), color=FLOW, width=1.2)
        host(c, (xs[1], y), pocket=True)
        guest(c, (xs[1] + 0.04, y), green)
        c.arrow((2.66, y), (3.0, y), color=FLOW, width=1.2)
        host(c, (xs[2], y))
        if green:
            mito(c, (xs[0] - 0.12, y + 0.24), 0.26, 0.12, turns_in(3), width=0.6)
            mito(c, (xs[1] - 0.1, y + 0.3), 0.26, 0.12, turns_in(3), width=0.6)
            mito(c, (xs[2] - 0.02, y + 0.31), 0.26, 0.12, turns_in(3), width=0.6)
        guest(c, (xs[2], y), green, skins=2)
        for p, q, words, col in (((4.08, y + 0.3), (xs[2] + 0.17, y + 0.14), r"outer skin:\\from the host", OUTER),
                                 ((4.08, y - 0.24), (xs[2] + 0.15, y - 0.08), r"inner skin:\\the bacterium's", INNER)):
            lead(c, p, q)
            lines(c, p, words, pos="right", align="left", gap=1.5, color=col, size="footnotesize")
        c.text((xs[2], y - 0.52), "chloroplast" if green else "mitochondrion", pos="below", gap=1.0)
        c.text((1.0, y - 0.52), "a green bacterium" if green else "a bacterium that burns food", pos="below", gap=1.0)
    c.text((5.08, 0.02), "not to scale", pos="above left", color="muted", gap=0)
