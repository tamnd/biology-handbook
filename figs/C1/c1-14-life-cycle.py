"""C1, Chapter 14, fig:life-cycle. The human life cycle as a ring. Our own schematic drawing, not to scale.

Meiosis halves the number and fertilisation doubles it, so the count returns to 46 each generation. The halving step
is drawn in the accent, because it is the one step this chapter is about.
"""

from _c1_14 import CODE, FATHER, MOTHER, cell, rod, w  # noqa: F401
from bhb.figlib import bio, figure

ALT = ("A ring. A diploid body cell with 46 chromosomes undergoes meiosis to give haploid gametes with 23. An egg and"
       " a sperm, each 23, join at fertilisation to give a diploid zygote with 46. The zygote grows by mitosis into a"
       " body, which makes new gametes. Meiosis halves the number and fertilisation doubles it.")

N1, N2, N3 = (0.0, 4.2), (4.16, -2.4), (-4.16, -2.4)


def pairs(c, cx, cy, n=2):
    for i in range(n):
        x = cx - 0.4 + 0.8 * i
        rod(c, x - 0.16, cy, 1.0, MOTHER, p=0.5)
        rod(c, x + 0.16, cy, 1.0, FATHER, p=0.5)


@figure("c1-14-life-cycle", size=(w(0.8), 3.4), alt=ALT)
def life_cycle(c):
    c.circle((0, 0.0), 4.8, color="light", width=1.0)

    cell(c, N1[0], N1[1], 1.2, 1.1)
    pairs(c, N1[0], N1[1], 2)
    c.text((N1[0], N1[1] - 1.3), "body cell, diploid 46", pos="below")

    cell(c, N2[0] - 0.1, N2[1] + 0.8, 0.8, 0.6)
    for i in range(3):
        rod(c, N2[0] - 0.5 + 0.4 * i, N2[1] + 0.8, 0.8, MOTHER, p=0.5)
    c.text((N2[0] + 1.1, N2[1] + 0.8), "egg 23", pos="right")
    cell(c, N2[0] - 0.1, N2[1] - 0.8, 0.8, 0.6)
    for i in range(3):
        rod(c, N2[0] - 0.5 + 0.4 * i, N2[1] - 0.8, 0.8, FATHER, p=0.5)
    c.text((N2[0] + 1.1, N2[1] - 0.8), "sperm 23", pos="right")

    cell(c, N3[0], N3[1], 1.2, 1.1)
    pairs(c, N3[0], N3[1], 2)
    c.text((N3[0], N3[1] - 1.3), "zygote, diploid 46", pos="below")

    c.arrow((1.2, 3.6), (3.2, -0.9), color="accent")
    c.text((2.9, 1.7), "meiosis halves", pos="right", color="accent")
    c.arrow((2.9, -3.3), (-2.9, -3.3))
    c.text((0, -3.3), "fertilisation doubles", pos="below")
    c.arrow((-3.2, -0.9), (-1.2, 3.6))
    c.text((-2.9, 1.7), "mitosis grows", pos="left")
    bio.not_to_scale(c, (0, -4.6))
