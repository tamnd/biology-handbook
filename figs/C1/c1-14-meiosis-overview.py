"""C1, Chapter 14, fig:meiosis-overview. The four steps of meiosis on a cell with a long pair and a short pair.

Our own schematic drawing, not to scale. The halving is in panel 3, where whole pairs separate and the sisters stay
joined; panel 4 is like mitosis. The real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn so the
chromosomes can be told apart.
"""

from _c1_14 import CODE, FATHER, MOTHER, cell, centromere, chromatid, dyad, rod, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four panels of a cell with two pairs of chromosomes, a long pair and a short pair, mother's copies in one"
       " shade and father's in another. Panel 1: each chromosome is copied into two joined sisters. Panel 2: the two"
       " pairs line up across the middle, each as a group of four. Panel 3: the pairs separate into two cells, each"
       " with one long and one short chromosome, still as joined sisters. Panel 4: in each cell the sisters separate,"
       " giving four cells, each with one single long and one single short chromosome.")

PANELS = 4             # the strip of this many steps, named by the mechanism mech:meiosis in the chapter

LONG, SHORT = 2.8, 1.5


def single(c, cx, cy, length, color, patch=None, p=0.5):
    """One single chromosome (after the sisters have parted), with an optional crossed-over patch of the other shade."""
    y0, y1 = cy - p * length, cy + (1 - p) * length
    chromatid(c, cx, y0, y1, color, swap_to=patch, swap_frac=0.42)
    centromere(c, cx, cy, r=0.12)


@figure("c1-14-meiosis-overview", size=(w(1), 2.5), panels=4, alt=ALT)
def meiosis_overview(p1, p2, p3, p4):
    # Panel 1: copy. Each of the four chromosomes becomes two joined sister chromatids.
    cell(p1, 3, 5, 2.4, 4.3)
    dyad(p1, 1.9, 6.6, LONG, MOTHER)
    dyad(p1, 4.1, 6.6, LONG, FATHER)
    dyad(p1, 1.9, 3.0, SHORT, MOTHER)
    dyad(p1, 4.1, 3.0, SHORT, FATHER)
    p1.text((3, 9.9), "1 Copy", pos="above")

    # Panel 2: pair and line up. Each pair forms a bivalent across the plate, placed at random.
    cell(p2, 3, 5, 2.4, 4.3)
    p2.segment((0.7, 5), (5.3, 5), color="muted", width=0.8, dash="dashed")
    dyad(p2, 2.0, 6.7, LONG, MOTHER)          # long bivalent: mother up
    dyad(p2, 2.0, 3.3, LONG, FATHER)
    dyad(p2, 4.1, 6.1, SHORT, FATHER)         # short bivalent: father up (the random mix)
    dyad(p2, 4.1, 3.9, SHORT, MOTHER)
    p2.text((3, 9.9), "2 Pair and line up", pos="above")

    # Panel 3: separate the pairs (meiosis I). Homologues part, sisters stay joined. This is the halving.
    cell(p3, 3, 7.3, 2.3, 2.3)
    dyad(p3, 2.2, 7.3, LONG, MOTHER)
    dyad(p3, 4.1, 7.3, SHORT, FATHER)
    cell(p3, 3, 2.5, 2.3, 2.3)
    dyad(p3, 2.2, 2.5, LONG, FATHER)
    dyad(p3, 4.1, 2.5, SHORT, MOTHER)
    p3.text((3, 9.9), "3 Separate pairs", pos="above", color="accent")

    # Panel 4: separate the sisters (meiosis II). Four cells, each one single long and one single short chromosome.
    for cx, cy, lc, sc, lp, sp in [
            (1.6, 7.3, MOTHER, FATHER, None, None),
            (4.4, 7.3, MOTHER, FATHER, FATHER, None),
            (1.6, 2.5, FATHER, MOTHER, None, None),
            (4.4, 2.5, FATHER, MOTHER, MOTHER, None)]:
        cell(p4, cx, cy, 1.25, 2.1)
        single(p4, cx - 0.4, cy, LONG, lc, patch=lp)
        single(p4, cx + 0.5, cy, SHORT, sc, patch=sp)
    p4.text((3, 9.9), "4 Separate sisters", pos="above")
