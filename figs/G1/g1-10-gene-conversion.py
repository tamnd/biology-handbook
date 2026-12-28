"""G1, Chapter 10, fig:gene-conversion. A heterozygous meiosis should give four of each allele among the eight
spores, 4:4. Now and then an ascus shows six of one allele and two of the other, 6:2: one allele has been copied over
the other. This is gene conversion. The full mechanism is in Volume G9.
"""

from _g1_10 import CODE, ascus, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-10-gene-conversion", size=(w(0.9), 3.2), aspect="equal",
        alt="Two tall asci side by side, each holding eight spores in a file. The left ascus, labelled"
            " expected, four to four, reads four dark A spores above four light a spores. The right ascus,"
            " labelled gene conversion, six to two, reads six dark A spores above two light a spores, as though"
            " one light pair of spores had been rewritten dark. An arrow between them is labelled one allele"
            " copied over the other.")
def gene_conversion(c):
    ascus(c, 2.3, 5.4, "AAAAaaaa", r=0.24, gap=0.56, pair_gap=0.18)
    c.text((2.3, 0.2), "expected", pos="center", size="footnotesize")
    c.text((2.3, -0.2), "4 : 4", pos="center", size="footnotesize", color="mutedtext")
    ascus(c, 6.0, 5.4, "AAAAAAaa", r=0.24, gap=0.56, pair_gap=0.18)
    c.text((6.0, 0.2), "gene conversion", pos="center", size="footnotesize")
    c.text((6.0, -0.2), "6 : 2", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.15, 4.4), "one allele", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.15, 4.0), "copied over", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.15, 3.6), "the other", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((3.1, 3.17), (5.2, 3.17), color="ink", width=0.9)
