"""C1, Chapter 9, fig:mitochondrion (02-the-mitochondrion.md). The same cutaway as fig:opening-power, now fully
labelled: the two membranes, the gap between them, the cristae, the matrix, the ring of DNA and the ribosome grains.
A small row of ATP machines sits on one crista, where the ATP is made. Our own drawing from alberts2023; one unit of
the canvas is one micrometre, and a mitochondrion is about 1.5 micrometres long."""

import numpy as np

from bhb.figlib import figure

from _c1_09 import mito, scalebar

CODE = "C1"

LENGTH = 1.5
BAR = 0.5


def leader(c, text, tip, label_at, pos):
    """A short grey line from a part (tip) to its label, with the words at label_at."""
    c.segment(tip, label_at, color="muted", width=0.5)
    c.text(label_at, text, pos=pos)


@figure("c1-09-mitochondrion", size=(4.55, 3.2),
        alt="A mitochondrion cut lengthwise and labelled. A smooth outer membrane wraps the body. Just inside it an "
            "inner membrane folds into many thin shelves, the cristae. The space around the shelves is the matrix, "
            "which holds a ring of DNA and several ribosome grains. The narrow gap between the two membranes is "
            "labelled. A small row of ATP machines sits on one crista.")
def mitochondrion(c):
    assert LENGTH == 1.5 and BAR == 0.5
    mito(c, 0.0, 0.0, LENGTH, 0.82, cristae=6, dna=True, ribos=5, seed=5, machines=True)
    leader(c, "outer membrane (from the host)", (0.20, 0.41), (0.20, 1.05), "above")
    leader(c, "inner membrane (old bacterial skin)", (-0.52, 0.34), (-0.75, 0.80), "above left")
    leader(c, "cristae", (0.42, 0.30), (1.10, 0.62), "right")
    leader(c, "the gap between the membranes", (0.70, 0.12), (1.10, 0.18), "right")
    leader(c, "DNA ring", (-0.45, 0.02), (-1.10, 0.10), "left")
    leader(c, "ribosomes", (0.30, -0.10), (1.05, -0.28), "right")
    leader(c, "ATP made here", (0.0, -0.08), (-0.20, -0.72), "below")
    leader(c, "matrix", (-0.25, -0.20), (-1.00, -0.42), "left")
    scalebar(c, (-BAR / 2, -1.00), BAR, r"0.5\ \mu\mathrm{m}")
