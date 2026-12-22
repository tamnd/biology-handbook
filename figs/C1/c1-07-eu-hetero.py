"""C1, Chapter 7, fig:eu-hetero (05-the-same-book-different-pages.md). The same DNA in two states. Open euchromatin:
the nucleosome beads sit loosely spaced, a copying machine (polymerase) rides the bare DNA and an RNA strand comes off,
the gene is on. Dense heterochromatin: the beads are packed into a tight block with no room for a machine, the gene is
off. A schematic of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import CARRIER, DNA, READ, SHUT
from _c1_07 import bead, wavy

CODE = "C1"


@figure("c1-07-eu-hetero", size=(4.25, 2.4), panels=2,
        alt="Two states of the same DNA. Left, open chromatin: beads spaced loosely on the thread, a copying machine "
            "on a bare stretch with an RNA strand coming off, marked on. Right, packed chromatin: the beads pressed "
            "into a tight block with no machine, marked off.")
def eu_hetero(a, b):
    # Left: open euchromatin, read by a copying machine.
    a.polyline(wavy(-2.6, 2.6, 0.0, amp=0.18, waves=5, n=120), color=DNA, width=1.0)
    for x in (-2.1, -1.3, 1.6, 2.3):
        bead(a, (x, 0.12 * np.sin(x * 2)), 0.3)
    a.rounded_rect(-0.4, -0.5, 0.6, 0.6, 0.25, fill=tint(CARRIER, 0.4), color=CARRIER, width=1.0)
    a.polyline(wavy(0.3, 1.1, 0.9, amp=0.12, waves=3, n=40), color="rna", width=1.2)
    a.text((0.1, 1.3), "copying machine", pos="above", color=CARRIER, size="footnotesize")
    a.text((0, -1.4), "open: can be read", pos="below", size="footnotesize")
    a.text((-2.2, 1.5), r"\textbf{on}", pos="above", color=READ)

    # Right: dense heterochromatin, no room for a machine.
    for r in range(4):
        for col in range(5):
            bead(b, (-1.6 + col * 0.8, 1.0 - r * 0.62), 0.32)
    b.text((0, -1.4), "packed: cannot", pos="below", size="footnotesize")
    b.text((-2.0, 1.9), r"\textbf{off}", pos="above", color=SHUT)
