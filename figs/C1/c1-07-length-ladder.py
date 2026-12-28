"""C1, Chapter 7, fig:length-ladder (04-beads-fibres-and-chromosomes.md). The packing of the DNA thread in five steps,
each shorter and thicker than the last: the bare helix (2 nm), the helix wound on histone beads (beads on a string,
11 nm), the string coiled into a fibre (30 nm), the fibre thrown into loops on a scaffold, and the short fat rod of a
chromosome ready for division. One thread colour throughout. Each rung is drawn at its own zoom, not to scale between
rungs. A drawing of our own."""

import numpy as np

from _c1_kit import inches, rod
from bhb.figlib import FULL, figure
from _c1_07 import DNA, HISTONE, bead, helix


CODE = "C1"
XS = (-11.0, -5.5, 0.0, 5.5, 11.0)


def fibre(c, x, y):
    """Rung 3: the string of beads coiled into a thicker fibre."""
    for k in range(18):
        h = y - 0.42 + 0.84 * k / 17
        bead(c, (x + 0.12 * np.sin(2.1 * k), h), 0.075, 20 * np.cos(2.1 * k))


def loops(c, x, y):
    """Rung 4: the fibre thrown into loops on a scaffold."""
    for k in range(6):
        h = y - 0.4 + 0.16 * k
        for s in (-1, 1):
            c.spline([(x, h - 0.05), (x + s * 0.2, h - 0.07), (x + s * 0.34, h), (x + s * 0.2, h + 0.07), (x, h + 0.05)],
                     color=DNA, width=1.8)
    c.segment((x, y - 0.5), (x, y + 0.5), color=HISTONE, width=3.0)


@figure("c1-07-length-ladder", size=(FULL, 2.05),
        alt="Five rungs left to right, thin to thick, all in the one DNA-thread colour. The bare helix two nanometres "
            "wide, the helix wound on histone beads at eleven nanometres (beads on a string), the beads coiled into a "
            "thirty nanometre fibre, the fibre looped on a scaffold, and a short fat chromosome. Not to scale between "
            "rungs.")
def length_ladder(c):
    inches(c, FULL, 2.05)
    xs, y = (0.35, 1.38, 2.5, 3.55, 4.68), 1.0
    helix(c, (xs[0], y - 0.5), (xs[0], y + 0.5), turns=4, amp=0.055)
    c.spline([(xs[1], y - 0.5)] + [(xs[1] + (0.05 if k % 2 else -0.05), y - 0.36 + 0.24 * k) for k in range(4)] +
             [(xs[1], y + 0.5)], color=DNA, width=1.2)
    for k in range(4):
        bead(c, (xs[1] + (0.05 if k % 2 else -0.05), y - 0.36 + 0.24 * k), 0.09, 90 + 20 * (-1) ** k)
    fibre(c, xs[2], y)
    loops(c, xs[3], y)
    rod(c, (xs[4], y), 1.0, 0.34, 0.4, [(0.08, 0.16), (0.24, 0.3), (0.5, 0.6), (0.68, 0.72), (0.82, 0.9)], width=1.1)
    for a, b in zip(xs, xs[1:]):
        c.arrow(((a + b) / 2 - 0.13, y), ((a + b) / 2 + 0.13, y), color="muted", width=0.8)
    for k, (x, name, wide) in enumerate(zip(xs, ("helix", "beads on a string", "fibre", "loops", "chromosome"),
                                            ("2 nm", "11 nm", "30 nm", "", ""))):
        c.text((x, 1.8), name, pos="center")
        c.text((x, 1.62), str(k + 1), pos="center", color="muted", size="footnotesize")
        if wide:
            c.text((x, 0.36), wide, pos="center")
    c.label((xs[2], 0.02), r"\itshape not to scale between rungs", pos="above", gap=0, math=False, color="muted")
