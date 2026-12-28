"""C1, Chapter 9, fig:chloroplast (03-the-chloroplast.md). A chloroplast cut open and labelled: a double-membrane
envelope, the stroma, flat green thylakoid bags, some stacked into grana, a ring of DNA, ribosome grains and pale
starch grains. Our own drawing from the shapes in alberts2023; one unit of the canvas is one micrometre, and a
chloroplast is about 5 micrometres long."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure
from bhb.figlib import physics as ph
from _c1_09 import (DNA, GREEN, OUTER, RIBO, STARCH, chloroplast, disc, dna_ring, granum, lead, ribosomes, scalebar, starch)


CODE = "C1"

LONG = 5.0            # a chloroplast is about 5 µm long (alberts2023)
BAR = 1.0             # the scale bar, 1 µm


@figure("c1-09-chloroplast", size=(4.55, 3.2),
        alt="A chloroplast cut open and labelled. A smooth envelope of two membranes wraps the body. Inside floats "
            "the stroma. Suspended in it are flat green thylakoid bags, some stacked into piles, the grana. The "
            "stroma holds a small ring of DNA, several ribosome grains and two pale starch grains.")
def chloroplast_cut(c):
    inches(c, 4.55, 3.2)
    assert LONG == 5.0 and BAR == 1.0
    at, long = np.array([2.24, 1.6]), 2.8
    piles = [(-0.78, 0.18, 0.42), (0.0, 0.18, 0.46), (0.76, 0.18, 0.4)]
    chloroplast(c, at, long, 1.62, piles, n=6, links=[(0, 1, 1), (0, 1, 4), (1, 2, 2), (1, 2, 5)], step=0.105, gap=0.06)
    disc(c, at + [0.0, -0.36], 0.95, 0.07)
    dna_ring(c, tuple(at + [-0.72, -0.4]), 0.12)
    starch(c, tuple(at + [0.76, -0.38]), 0.36)
    ribosomes(c, [at + p for p in ((-0.42, -0.5), (-0.3, -0.62), (0.05, -0.55), (0.32, -0.62), (0.45, -0.52), (-1.12, -0.12))], 0.026)
    for p, q, words, pos, col in (
            ((1.0, 2.72), at + (-0.75, 0.735), r"envelope\\(two membranes)", "above", OUTER),
            ((2.5, 2.72), at + (0.12, 0.5), "granum", "above", GREEN),
            ((3.72, 2.42), at + (0.9, 0.4), r"chlorophyll\\catches light\\here", "right", GREEN),
            ((3.72, 1.3), at + (0.9, -0.36), "starch", "right", STARCH),
            ((3.3, 0.62), at + (0.46, -0.53), "ribosomes", "below", RIBO),
            ((0.78, 1.12), at + (-0.84, -0.4), "DNA ring", "left", DNA),
            ((0.78, 1.62), at + (-1.18, 0.05), "stroma", "left", "ink"),
            ((1.3, 0.62), at + (-0.3, -0.365), "thylakoid", "below", GREEN)):
        lead(c, p, q)
        lines(c, p, words, pos=pos, align="left" if pos == "right" else "center", gap=1.5, color=col)
    scalebar(c, (at[0], 0.36), long * BAR / LONG, r"1\ \mu\mathrm{m}")
