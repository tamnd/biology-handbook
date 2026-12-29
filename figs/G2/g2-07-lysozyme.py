"""G2, Chapter 7, fig:g2-07-lysozyme. Two faults in the lysozyme gene of T4 and the five amino acids between them."""

from _g2_07 import CODE, FIVE, NAME, PLUM, RED, TABLE, THREE, bead, inch, letters, lines, say  # noqa: F401
from bhb.figlib import figure

STEP, WORD, LEFT = 0.158, 0.6, 1.22
NORMAL = "AAA AGU CCA UCA CUU AAU GCU".split()
FAULTY = "AAA GUC CAU CAC UUA AUG GCU".split()


def row(c, y, words, side, red=()):
    """The codons of a row, with the beads above (side = 1) or below (side = -1)."""
    x = [LEFT + k * WORD for k in range(len(words))]
    high = y + (0.45 if side > 0 else -0.25)
    c.segment((x[0], high), (x[-1], high), color="ink", width=1.2)
    for k, word in enumerate(words):
        letters(c, x[k] - STEP, y, word[:2] if red and k == 5 else word, STEP, 0.072)
        bead(c, x[k], high, NAME[TABLE[word]], 0.18, RED if k in red else PLUM)
    c.text((x[0] - 0.24, y + 0.1), FIVE, pos="left", gap=2)
    c.text((x[-1] + 0.24, y + 0.1), THREE, pos="right", gap=2)
    return x


@figure(
    "g2-07-lysozyme",
    size=(5.29, 2.35),
    alt=(
        "Two rows of codons with beads. Above, normal: AAA AGU CCA UCA CUU AAU GCU, with Lys Ser Pro Ser Leu Asn Ala. An "
        "arrow marks the first A of AGU, which is lost. Below, two faults: AAA GUC CAU CAC UUA AUG GCU, with Lys Val His His "
        "Leu Met Ala. The G at the end of AUG is red, for it was added. The five beads in the middle are red."
    ))
def lysozyme(c):
    inch(c)
    x = row(c, 1.35, NORMAL, 1)
    row(c, 0.35, FAULTY, -1, red=range(1, 6))
    lines(c, (0.0, 1.45), "normal", pos="right", align="left", gap=0)
    lines(c, (0.0, 0.45), "two faults", pos="right", align="left", gap=0)
    lost = x[1] - STEP
    c.path([(lost - 0.082, 1.31), (lost + 0.082, 1.31), (lost + 0.082, 1.6), (lost - 0.082, 1.6)], color="series5", width=1.3, dash="dashed", closed=True)
    c.arrow((lost, 1.29), (lost, 1.06), color="series5", width=1.2)
    say(c, lost, 0.96, "A lost")
    more = x[5] + STEP
    c.rounded_rect(more - 0.072, 0.35, more + 0.072, 0.565, 0.015, fill=RED, color="series5", width=1.4)
    c.text((more, 0.4575), r"\smash{G}\vphantom{H}")
    say(c, more, 0.96, "G added")
    c.arrow((more, 0.87), (more, 0.6), color="series5", width=1.2)
