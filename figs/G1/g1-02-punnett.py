"""G1, Chapter 2, fig:punnett. The Punnett square for the monohybrid cross Rr by Rr: one RR, two Rr and one rr, a

genotype ratio of 1:2:1 and, since RR and Rr both look round, a phenotype ratio of 3 round to 1 wrinkled.
"""

from _g1_02 import CODE, punnett, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-02-punnett", size=(w(0.7), 3.0), aspect="equal",
        alt="A two by two Punnett square. The father's sex cells R and r label the two columns; the mother's sex cells"
            " R and r label the two rows. The four inner cells read R R, R r in the top row and R r, r r in the bottom"
            " row. The three round cells R R, R r and R r are shaded in the accent colour and the one wrinkled cell r r"
            " is pale. A note reads one R R, two R r, one r r: three round to one wrinkled.")
def punnett_square(c):
    punnett(c, x0=0.6, ytop=3.3, cell=1.1,
            top=["R", "r"], side=["R", "r"],
            contents=[["RR", "Rr"], ["Rr", "rr"]],
            shaded={(0, 0), (0, 1), (1, 0)})
    c.text((1.7, 3.95), "father", pos="above", size="footnotesize", color="mutedtext")
    c.text((0.0, 2.2), "mother", pos="left", size="footnotesize", color="mutedtext")
    c.text((1.7, 0.55), "1 RR : 2 Rr : 1 rr", pos="center", size="footnotesize")
    c.text((1.7, 0.1), "3 round : 1 wrinkled", pos="center", size="footnotesize")
