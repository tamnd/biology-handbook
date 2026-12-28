"""C1, Chapter 14, fig:meiosis-overview. The four steps of meiosis on a cell with a long pair and a short pair.

Our own schematic drawing, not to scale. The halving is in panel 3, where whole pairs separate and the sisters stay
joined; panel 4 is like mitosis. The real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn so the
chromosomes can be told apart.
"""

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_14 import CODE, FATHER, LONG, MOTHER, SHORT, SPINDLE, SWAPPED, cell, dyad, single, w  # noqa: F401

ALT = ("Four panels of a cell with two pairs of chromosomes, a long pair and a short pair, mother's copies in one"
       " shade and father's in another. Panel 1: each chromosome is copied into two joined sisters. Panel 2: the two"
       " pairs line up across the middle, each as a group of four. Panel 3: the pairs separate into two cells, each"
       " with one long and one short chromosome, still as joined sisters. Panel 4: in each cell the sisters separate,"
       " giving four cells, each with one single long and one single short chromosome.")

PANELS = 4          # one step of the picture for each step of the mechanism


@figure("c1-14-meiosis-overview", size=(w(1), 2.5), alt=ALT)
def meiosis_overview(c):
    inches(c, w(1), 2.5)
    y = 0.98
    for k, words in enumerate(("1 Copy", r"2 Pair and\\line up", r"3 Separate\\the pairs", r"4 Separate\\the sisters")):
        x = 0.62 + 1.31 * k
        lines(c, (x, 2.18), words, color="accent" if k == 2 else "ink")
        if k < 3:
            c.arrow((x + 0.59, y), (x + 0.75, y), width=1.2)
        if k == 0:
            cell(c, (x, y), 0.55, 0.72)
            dyad(c, (x - 0.2, y + 0.2), LONG, MOTHER, 14)
            dyad(c, (x + 0.2, y - 0.22), LONG, FATHER, -16)
            dyad(c, (x + 0.24, y + 0.3), SHORT, MOTHER, -24)
            dyad(c, (x - 0.2, y - 0.33), SHORT, FATHER, 30)
        elif k == 1:
            cell(c, (x, y), 0.55, 0.72)
            for q, long, up in ((x - 0.17, LONG, 0), (x + 0.26, SHORT, 1)):
                for s in (-1, 1):
                    c.segment((x, y - s * 0.62), (q, y - s * 0.14), color=SPINDLE, width=0.7)
                    dyad(c, (q, y - s * 0.09), long, (MOTHER, FATHER)[(s > 0) != up], 90)
        elif k == 2:
            for s in (-1, 1):
                at = (x, y + s * 0.42)
                cell(c, at, 0.5, 0.36)
                a, b = SWAPPED[s < 0], SWAPPED[s > 0]
                dyad(c, (at[0] - 0.14, at[1]), LONG, a)
                dyad(c, (at[0] + 0.2, at[1]), SHORT, b)
        else:
            for s in (-1, 1):
                a, b = SWAPPED[s < 0], SWAPPED[s > 0]
                for j in (0, 1):
                    at = (x + (-0.27, 0.27)[j], y + s * 0.42)
                    cell(c, at, 0.24, 0.33)
                    single(c, (at[0] - 0.08, at[1]), LONG, a[j])
                    single(c, (at[0] + 0.1, at[1]), SHORT, b[j])
