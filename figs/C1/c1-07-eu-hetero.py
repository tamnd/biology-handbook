"""C1, Chapter 7, fig:eu-hetero (05-the-same-book-different-pages.md). The same DNA in two states. Open euchromatin:
the nucleosome beads sit loosely spaced, a copying machine (polymerase) rides the bare DNA and an RNA strand comes off,
the gene is on. Dense heterochromatin: the beads are packed into a tight block with no room for a machine, the gene is
off. A schematic of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import CARRIER, DNA, READ, SHUT, bead


CODE = "C1"


@figure("c1-07-eu-hetero", size=(4.55, 2.0), alt="Two states of the same DNA. Left, open chromatin: beads spaced loosely on the thread, a copying machine "
            "on a bare stretch with an RNA strand coming off, marked on. Right, packed chromatin: the beads pressed "
            "into a tight block with no machine, marked off.")
def eu_hetero(c):
    inches(c, 4.55, 2.0)
    # Left: open chromatin, read by a copying machine.
    y = 0.95
    at = [(0.2, y + 0.06, 20), (0.52, y - 0.08, -15), (1.62, y - 0.06, 12), (1.95, y + 0.07, -20)]
    c.spline([(0, y - 0.05)] + [(a, b) for a, b, _ in at[:2]] + [(0.78, y), (1.1, y), (1.4, y)] +
             [(a, b) for a, b, _ in at[2:]] + [(2.15, y)], color=DNA, width=1.3)
    for a, b, turn in at:
        bead(c, (a, b), 0.13, turn)
    c.polygon(shape.place(shape.blob(0.23, 0.17, rough=0.05, rs=shape.rng("machine")), (1.09, y + 0.03)),
              fill=tint(CARRIER, 0.6), color=CARRIER, width=1.0)
    c.segment((0.84, y), (1.34, y), color=DNA, width=1.3)
    c.spline([(1.12, y + 0.02), (1.2, y + 0.24), (1.36, y + 0.28), (1.46, y + 0.42), (1.64, y + 0.42)], color="rna",
             width=1.4)
    c.text((1.68, y + 0.42), "RNA", pos="right", gap=0, color="rna")
    lines(c, (0.72, y + 0.52), r"copying\\machine", color=CARRIER)
    c.segment((0.88, y + 0.33), (0.99, y + 0.18), color="muted", width=0.5)
    c.text((1.07, 0.4), "open: can be read", pos="center")
    c.label((1.07, 0.12), r"\textbf{on}", pos="center", math=False, color=READ)
    # Right: packed chromatin, no room for a machine.
    for row in range(4):
        for k in range(6):
            bead(c, (2.86 + 0.235 * k + 0.1175 * (row % 2), 0.68 + 0.205 * row), 0.117, 35 * ((k + row) % 3) - 30)
    c.text((3.5, 0.4), "packed: cannot", pos="center")
    c.label((3.5, 0.12), r"\textbf{off}", pos="center", math=False, color=SHUT)
