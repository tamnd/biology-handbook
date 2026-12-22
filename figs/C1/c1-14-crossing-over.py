"""C1, Chapter 14, fig:crossing-over. One crossover in a bivalent makes each inner chromatid part mother, part father.

Our own schematic drawing, not to scale. The two inner chromatids break at the same place and rejoin across, so each
is part mother and part father below the chiasma.
"""

from _c1_14 import CODE, FATHER, MOTHER, centromere, chromatid, legend, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A bivalent of four chromatids. Two inner chromatids, one from each homologue, cross each other at one point."
       " After the swap, each of the two chromatids carries a length of the other shade below the crossing point, so"
       " each is part mother and part father.")

Y0, Y1 = 2.2, 8.0
CHI = 4.3                      # the height of the chiasma, the crossing point
FRAC = (CHI - Y0) / (Y1 - Y0)


@figure("c1-14-crossing-over", size=(w(0.8), 3.0), alt=ALT)
def crossing_over(c):
    # Mother homologue: two sisters, the inner one (right) swaps below the chiasma.
    chromatid(c, 2.0, Y0, Y1, MOTHER)
    chromatid(c, 2.7, Y0, Y1, MOTHER, swap_to=FATHER, swap_frac=FRAC)
    centromere(c, 2.35, Y1, r=0.3)
    # Father homologue: two sisters, the inner one (left) swaps below the chiasma.
    chromatid(c, 3.6, Y0, Y1, FATHER, swap_to=MOTHER, swap_frac=FRAC)
    chromatid(c, 4.3, Y0, Y1, FATHER)
    centromere(c, 3.95, Y1, r=0.3)
    # The crossing of the two inner chromatids at the chiasma.
    c.segment((2.7, CHI + 0.35), (3.6, CHI - 0.35), color="ink", width=1.0)
    c.segment((3.6, CHI + 0.35), (2.7, CHI - 0.35), color="ink", width=1.0)
    c.circle((3.15, CHI), 0.22, color="accent", width=1.4)
    c.text((4.6, CHI), "chiasma", pos="right", color="accent")
    legend(c, 0.5, 1.4, [(MOTHER, "mother"), (FATHER, "father")], dy=0.62)
