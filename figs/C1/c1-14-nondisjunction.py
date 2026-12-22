"""C1, Chapter 14, fig:nondisjunction. A pair of chromosome 21 that fails to separate gives one gamete two copies.

Our own schematic drawing, not to scale. Only the chromosome 21 pair is drawn clearly; the rest is a faint
background. The accent marks the fault, where one gamete ends with two copies and the other with none.
"""

from _c1_14 import CODE, FATHER, MOTHER, cell, dyad, rod, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two columns. The normal column: a pair separates, one homologue to each side, and each of the two gametes"
       " gets one copy. The fault column: the pair stays together and both homologues go to one side, so one gamete"
       " gets two copies and the other gets none.")

FAINT = "#C9CED6"
C21 = 1.0                      # the short chromosome 21, drawn small


def faint_background(c, cx, cy):
    for dx, dy in [(-1.6, 0.9), (1.5, 0.7), (-1.2, -0.9), (1.3, -0.8), (0.0, 1.2)]:
        rod(c, cx + dx, cy + dy, 1.0, FAINT)


@figure("c1-14-nondisjunction", size=(w(0.8), 3.4), alt=ALT)
def nondisjunction(c):
    # Left column: normal. The pair separates, one homologue to each gamete.
    cell(c, 3.4, 9.0, 2.3, 1.8)
    faint_background(c, 3.4, 9.0)
    dyad(c, 3.0, 9.0, C21, MOTHER)
    dyad(c, 3.9, 9.0, C21, FATHER)
    c.text((3.4, 11.2), "Normal", pos="above")
    c.arrow((3.0, 7.2), (2.0, 6.0))
    c.arrow((3.9, 7.2), (4.9, 6.0))
    cell(c, 1.9, 4.8, 1.2, 1.3)
    rod(c, 1.9, 4.8, C21, MOTHER)
    c.text((1.9, 3.4), "1 copy", pos="below")
    cell(c, 4.9, 4.8, 1.2, 1.3)
    rod(c, 4.9, 4.8, C21, FATHER)
    c.text((4.9, 3.4), "1 copy", pos="below")

    # Right column: fault. The pair stays together, both homologues to one gamete.
    cell(c, 10.4, 9.0, 2.3, 1.8)
    faint_background(c, 10.4, 9.0)
    dyad(c, 10.0, 9.0, C21, MOTHER)
    dyad(c, 10.9, 9.0, C21, FATHER)
    c.text((10.4, 11.2), "Fault", pos="above")
    c.arrow((10.4, 7.2), (8.8, 6.0), color="accent")
    cell(c, 8.7, 4.8, 1.3, 1.3)
    rod(c, 8.4, 4.8, C21, MOTHER)
    rod(c, 9.0, 4.8, C21, FATHER)
    c.circle((8.7, 4.8), 1.0, color="accent", width=1.5)
    c.text((8.7, 3.4), "2 copies", pos="below", color="accent")
    cell(c, 11.9, 4.8, 1.2, 1.3)
    c.text((11.9, 4.8), "none", pos="center", color="accent")
    c.text((11.9, 3.4), "0 copies", pos="below", color="accent")
