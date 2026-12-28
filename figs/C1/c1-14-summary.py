"""C1, Chapter 14, fig:summary. Copy once, divide twice, to four haploid cells; fertilisation remakes the diploid set.

Our own schematic drawing, not to scale. A side note marks the one pair that can fail to separate (Section 6). The
real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn.
"""

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_14 import FATHER, LONG, MOTHER, SHORT, SWAPPED, cell, dyad, lead, single, w

ALT = ("A strip from left to right. A diploid cell with 23 pairs, of which two are drawn, an arrow marked"
       " copy once, an arrow marked divide twice, four haploid cells each with 23 single chromosomes drawn as"
       " patchworks of two colours. Below, two of the cells join at fertilisation to remake a diploid cell. A"
       " side note marks the one pair that can fail to separate.")


@figure("c1-14-summary", size=(w(0.95), 2.75), alt=ALT)
def summary(c):
    inches(c, w(0.95), 2.75)
    y = 1.95
    cell(c, (0.46, y), 0.44, 0.33)
    for x, long, col in ((-0.22, LONG, MOTHER), (-0.07, LONG, FATHER), (0.1, SHORT, MOTHER), (0.23, SHORT, FATHER)):
        single(c, (0.46 + x, y), long, col)
    c.text((0.46, y - 0.35), "23 pairs, 46", pos="below")
    c.arrow((0.94, y), (1.3, y))
    lines(c, (1.12, y + 0.22), r"copy\\once", pos="above")
    m = 1.92
    cell(c, (m, y), 0.58, 0.36)
    for q, long, col in ((-0.38, LONG, MOTHER), (-0.16, LONG, FATHER), (0.13, SHORT, MOTHER), (0.33, SHORT, FATHER)):
        dyad(c, (m + q, y), long, col)
    c.circle((m + 0.23, y), 0.23, color="accent", width=1.4)
    c.arrow((2.53, y), (2.86, y))
    lines(c, (2.69, y + 0.22), r"divide\\twice", pos="above")
    xs = (3.12, 3.62, 4.12, 4.62)
    for x, a, b in zip(xs, (SWAPPED[0][0], SWAPPED[0][1], SWAPPED[1][0], SWAPPED[1][1]),
                       (SWAPPED[1][1], SWAPPED[1][0], SWAPPED[0][1], SWAPPED[0][0])):
        cell(c, (x, y), 0.235, 0.33)
        single(c, (x - 0.07, y), LONG, a)
        single(c, (x + 0.1, y), SHORT, b)
    c.text((3.87, y + 0.36), "four haploid cells, each 23", pos="above")
    z = (3.87, 0.62)
    for x, s in ((xs[1], -1), (xs[2], 1)):
        c.arrow((x + s * 0.02, y - 0.36), (z[0] + s * 0.17, z[1] + 0.36))
    cell(c, z, 0.44, 0.33)
    for x, long, p in ((-0.22, LONG, SWAPPED[0][1]), (-0.07, LONG, SWAPPED[1][0]), (0.1, SHORT, SWAPPED[1][0]), (0.23, SHORT, SWAPPED[0][1])):
        single(c, (z[0] + x, z[1]), long, p)
    c.text((z[0], z[1] - 0.35), "23 pairs, 46", pos="below")
    c.text((3.57, 1.2), "fertilisation", pos="left")
    lead(c, (1.6, 1.12), (m + 0.17, y - 0.23))
    lines(c, (1.4, 1.1), r"this pair can fail\\to separate (Section 6)", pos="below", color="accent")
