"""C1, Chapter 9, fig:chloroplast (03-the-chloroplast.md). A chloroplast cut open and labelled: a double-membrane
envelope, the stroma, flat green thylakoid bags, some stacked into grana, a ring of DNA, ribosome grains and pale
starch grains. Our own drawing from the shapes in alberts2023; one unit of the canvas is one micrometre, and a
chloroplast is about 5 micrometres long."""

import numpy as np

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

from _c1_09 import DNA, GREEN, STARCH, dna_ring, granum, ribosomes, scalebar

CODE = "C1"

LONG = 5.0            # a chloroplast is about 5 µm long (alberts2023)
BAR = 1.0             # the scale bar, 1 µm


def leader(c, text, tip, label_at, pos, color="ink"):
    c.segment(tip, label_at, color="muted", width=0.5)
    c.text(label_at, text, pos=pos, color=color)


@figure("c1-09-chloroplast", size=(4.55, 3.2),
        alt="A chloroplast cut open and labelled. A smooth envelope of two membranes wraps the body. Inside floats "
            "the stroma. Suspended in it are flat green thylakoid bags, some stacked into piles, the grana. The "
            "stroma holds a small ring of DNA, several ribosome grains and two pale starch grains.")
def chloroplast(c):
    assert LONG == 5.0 and BAR == 1.0
    a, b = LONG / 2, 1.5
    ph.ellipse(c, (0, 0), a, b, fill=tint("muted", 0.9), color="membrane", width=2.2)
    ph.ellipse(c, (0, 0), a - 0.12, b - 0.12, color="membrane", width=1.3)
    # grana: three stacks of flat green discs
    for gx in (-1.3, 0.0, 1.35):
        granum(c, gx, 0.35, 5, 0.42, 0.075, 0.17)
    # free thylakoids running through the stroma between the grana
    for y in (-0.55, -0.9):
        ph.ellipse(c, (0.0, y), 1.6, 0.08, fill=tint(GREEN, 0.45), color=GREEN, width=0.8)
    dna_ring(c, (-1.55, -0.55), 0.22)
    ribosomes(c, (1.5, -0.5), (0.4, 0.4), 6, 0.06, seed=4)
    for sx in (0.75, 1.55):
        c.circle((sx, 0.55), 0.17, fill=tint(STARCH, 0.55), color=STARCH, width=0.8)
    leader(c, "envelope (two membranes)", (1.7, 0.95), (2.2, 1.55), "above")
    leader(c, "stroma", (0.7, -0.3), (0.2, -1.55), "below")
    leader(c, "thylakoid", (-1.35, -0.9), (-2.3, -1.2), "left")
    leader(c, "granum", (0.0, 0.70), (0.0, 1.55), "above")
    leader(c, "DNA ring", (-1.55, -0.55), (-2.5, -0.1), "left", color=DNA)
    leader(c, "ribosomes", (1.7, -0.5), (2.5, -0.5), "right", color="rna")
    leader(c, "starch", (1.55, 0.55), (2.5, 0.9), "right", color=STARCH)
    scalebar(c, (-BAR / 2, -1.85), BAR, r"1\ \mu\mathrm{m}")
