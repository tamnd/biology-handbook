"""G1, Chapter 10, fig:gene-conversion. A heterozygous meiosis should give four of each allele among the eight
spores, 4:4. Now and then an ascus shows six of one allele and two of the other, 6:2: one allele has been copied over
the other. This is gene conversion. The full mechanism is in Volume G9.
"""

from _g1_10 import CODE, ascus, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-10-gene-conversion", size=(w(0.9), 3.2), aspect="equal",
        alt="Two vertical asci side by side, each holding eight spores grouped as four pairs. The left ascus, labelled"
            " expected 4:4, has its top four spores dark and its bottom four pale. The right ascus, labelled gene"
            " conversion 6:2, has six dark spores and only two pale ones: one pale spore where a dark one was"
            " expected has been copied over to dark. A note reads one allele copied over the other, at a low rate.")
def gene_conversion(c):
    ascus(c, 2.3, 5.4, "AAAAaaaa", r=0.24, gap=0.56, pair_gap=0.18)
    c.text((2.3, 0.7), "expected", pos="center", size="footnotesize")
    c.text((2.3, 0.3), "4 : 4", pos="center", size="footnotesize", color="mutedtext")
    ascus(c, 6.0, 5.4, "AAAAAAaa", r=0.24, gap=0.56, pair_gap=0.18)
    c.text((6.0, 0.7), "gene conversion", pos="center", size="footnotesize")
    c.text((6.0, 0.3), "6 : 2", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.15, 3.0), "one allele", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.15, 2.6), "copied over", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.15, 2.2), "the other", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((4.15, 4.0), (5.2, 4.3), color="ink", width=0.9)
