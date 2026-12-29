"""G2, Chapter 14, fig:g2-14-intron-test (section 4). An intron as a trap: does the element travel as DNA or as RNA?"""

import numpy as np

from _g2_14 import ELEM, HOST, bar, head, inch, rna, say, start, tick, w, wave
from bhb.figlib import figure

W, H = w(1), 3.50
A, B = 1.30, 4.02         # the middles of the two ways


def element(c, x, y, intron=True, high=0.18):
    """The marked element: two boxes and, between them, the intron as a thin line."""
    if intron:
        bar(c, x - 0.62, x - 0.16, y, high, fill=ELEM)
        bar(c, x + 0.16, x + 0.62, y, high, fill=ELEM)
        c.path([(x - 0.16, y), (x + 0.16, y)], color="dna", width=1.6)
    else:
        bar(c, x - 0.46, x + 0.46, y, high, fill=ELEM)
        c.path([(x, y - high / 2), (x, y + high / 2)], color="white", width=1.0)


def place(c, x, y, intron):
    """The new place, with the element in it."""
    d = 0.62 if intron else 0.46
    bar(c, x - 1.02, x - d, y, 0.18)
    bar(c, x + d, x + 1.02, y, 0.18)
    element(c, x, y, intron)


def message(c, x, y, intron):
    if intron:
        rna(c, [(x - 0.62, y), (x - 0.16, y)], 5.0)
        rna(c, [(x + 0.16, y), (x + 0.62, y)], 5.0)
        rna(c, np.array([(x - 0.16, y), (x - 0.10, y + 0.10), (x, y + 0.14), (x + 0.10, y + 0.10), (x + 0.16, y)]), 1.8)
    else:
        rna(c, [(x - 0.46, y), (x + 0.46, y)], 5.0)
        c.path([(x, y - 0.035), (x, y + 0.035)], color="white", width=1.0)


@figure("g2-14-intron-test", size=(W, H), aspect="equal",
        alt="Above: a bar of DNA, an element with an intron drawn as a thin line between two boxes. Two ways lead down. Left way, as DNA: the element is cut out or copied as DNA, and the new copy still has "
            "its intron. Right way, as RNA: an orange RNA with the intron, then the RNA without it, then a DNA copy without the intron at the new place. A mark says that the new copies in yeast looked "
            "like those at the right.")
def trap(c):
    inch(c, W, H)
    m = W / 2
    # the marked element
    y = 2.94
    c.path([(m - 1.10, y), (m + 1.02, y)], color="dna", width=1.6)
    element(c, m, y)
    start(c, m - 0.86, y, long=0.24, up=0.17)
    say(c, m, y + 0.36, "marked element")
    say(c, m + 0.05, y - 0.23, "intron")
    say(c, m - 1.16, y + 0.17, "switch: galactose", "left")
    # the ways
    c.arrow((m - 0.72, 2.72), (A + 0.42, 2.46), color="ink", width=1.4)
    c.arrow((m + 0.72, 2.72), (B - 0.42, 2.46), color="ink", width=1.4)
    head(c, A - 0.10, 2.33, "if it moves as DNA")
    head(c, B + 0.10, 2.33, "if it moves as RNA")
    c.path([(m, 0.08), (m, 2.45)], color="light", width=0.6)
    element(c, A, 1.52)
    c.arrow((A, 1.32), (A, 0.94), color="ink", width=1.3)
    place(c, A, 0.76, True)
    say(c, A, 0.40, "the new copy has the intron")
    # through RNA
    message(c, B, 1.96, True)
    c.arrow((B, 1.86), (B, 1.60), color="ink", width=1.3)
    say(c, B + 0.10, 1.73, "splicing", "right")
    message(c, B, 1.46, False)
    c.arrow((B, 1.36), (B, 0.94), color="ink", width=1.3)
    say(c, B + 0.10, 1.15, "copied into DNA", "right")
    place(c, B, 0.76, False)
    say(c, B, 0.40, "the new copy has no intron")
    tick(c, B - 0.70, 0.16, 1.1)
    head(c, B - 0.50, 0.15, "found in yeast", "right")
