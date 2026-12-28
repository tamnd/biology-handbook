"""C1, Chapter 9, fig:mitochondrion (02-the-mitochondrion.md). The same cutaway as fig:opening-power, now fully
labelled: the two membranes, the gap between them, the cristae, the matrix, the ring of DNA and the ribosome grains.
A small row of ATP machines sits on one crista, where the ATP is made. Our own drawing from alberts2023; one unit of
the canvas is one micrometre, and a mitochondrion is about 1.5 micrometres long."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_09 import ATP, DNA, INNER, OUTER, RIBO, dna_ring, lead, mito, ribosomes, scalebar


CODE = "C1"

LENGTH = 1.5
BAR = 0.5


@figure("c1-09-mitochondrion", size=(4.8, 3.2),
        alt="A mitochondrion cut lengthwise and labelled. A smooth outer membrane wraps the body. Just inside it an "
            "inner membrane folds into many thin shelves, the cristae. The space around the shelves is the matrix, "
            "which holds a ring of DNA and several ribosome grains. The narrow gap between the two membranes is "
            "labelled. A small row of ATP machines sits on one crista.")
def mitochondrion(c):
    inches(c, 4.8, 3.2)
    assert LENGTH == 1.5 and BAR == 0.5
    long, wide, at = 2.76, 1.36, (2.3, 1.66)
    folds = [(-0.5, 1, 0.74), (-0.3, -1, 0.72), (-0.1, 1, 0.74), (0.1, -1, 0.7), (0.32, 1, 0.74), (0.54, -1, 0.72)]
    to = mito(c, at, long, wide, folds, bend=0.08, lumen=0.09, gap=0.085, width=1.1)
    dna_ring(c, to(-0.77, -0.05), 0.16)
    ribosomes(c, [to(x, y) for x, y in ((-0.4, 0.55), (-0.2, -0.2), (-0.2, 0.68), (0.0, 0.1), (0.0, -0.68), (0.21, 0.62), (0.22, -0.4),
                                        (0.44, 0.6), (0.7, 0.5), (0.86, 0.0))], 0.026)
    # The ATP machines: a row on both faces of one fold.
    for y in (-0.62, -0.36, -0.1, 0.16):
        for s in (-1, 1):
            p = to(0.54, y) + [s * 0.075, 0]
            c.circle(tuple(p), 0.024, fill=ATP, color=ATP, width=0.4)
    for p, q, words, pos, col in (
            ((1.5, 2.72), to(-0.45, 1.15), r"outer membrane\\(from the host)", "above", OUTER),
            ((3.45, 2.66), to(0.43, 1.0), r"inner membrane\\(old bacterial skin)", "above", INNER),
            ((3.86, 1.95), to(0.985, 0.25) + [0.025, 0.01], r"gap between\\the membranes", "right", "ink"),
            ((3.86, 1.3), to(0.86, 0.0) + [0.02, 0], "ribosomes", "right", RIBO),
            ((3.45, 0.72), to(0.54, -0.36) + [0.09, 0], r"ATP made here", "below", ATP),
            ((0.78, 2.1), to(-0.5, 0.35), "cristae", "left", INNER),
            ((0.78, 1.55), to(-0.77, -0.05) - [0.165, 0], "DNA ring", "left", DNA),
            ((0.78, 1.0), to(-0.62, -0.72), "matrix", "left", "ink")):
        lead(c, p, q)
        lines(c, p, words, pos=pos, align="left" if pos == "right" else "right" if pos == "left" else "center", gap=1.5, color=col)
    scalebar(c, (at[0], 0.42), long * BAR / LENGTH, r"0.5\ \mu\mathrm{m}")
