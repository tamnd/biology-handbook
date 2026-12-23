"""G1, Chapter 7, fig:two-cistrons. Benzer's phage system. The rII region of phage T4 is two genes, rIIA and rIIB,

side by side. An rII mutant grows on strain B, where it makes large sharp plaques, but not on strain K-12 carrying
lambda, where only wild-type phage grows. Plating on K-12(lambda) picks the rare wild-type phage from a vast number
of mutants.
"""

from _g1_07 import CODE, dish, phage, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-07-two-cistrons", size=(w(0.9), 3.0), aspect="equal",
        alt="At the top, a short bar for the rII region of phage T4, divided into two parts by a line down the"
            " middle, the left part labelled rIIA and the right part labelled rIIB, with a brace above reading rII."
            " Below are two dishes. The left dish, labelled strain B, is a grey lawn with several large sharp-edged"
            " plaques, and a caption rII mutants grow here. The right dish, labelled strain K-12 with lambda, is a"
            " grey lawn with only one or two plaques, and a caption only wild type grows here. A small phage, a head"
            " on a tailed base, sits between the two dishes.")
def two_cistrons(c):
    c.rounded_rect(3.0, 6.0, 8.0, 6.4, 0.1, color="ink", width=1.0)
    c.segment((5.5, 6.0), (5.5, 6.4), color="muted", width=0.8)
    c.text((4.25, 5.72), "rIIA", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.75, 5.72), "rIIB", pos="center", size="footnotesize", color="mutedtext")
    c.brace((3.0, 6.5), (8.0, 6.5), "rII", size="footnotesize")

    dish(c, 2.6, 2.8, 1.6, plaques=[(-0.6, 0.5, 0.35), (0.5, 0.6, 0.3), (0.2, -0.5, 0.38),
                                    (-0.5, -0.4, 0.3), (0.75, -0.1, 0.25)])
    c.text((2.6, 4.7), "strain B", pos="center", size="footnotesize")
    c.text((2.6, 0.8), "rII mutants grow here", pos="center", size="footnotesize", color="mutedtext")

    dish(c, 8.4, 2.8, 1.6, plaques=[(-0.2, 0.3, 0.28), (0.4, -0.3, 0.24)])
    c.text((8.4, 4.7), "strain K-12(\u03bb)", pos="center", size="footnotesize")
    c.text((8.4, 0.8), "only wild type grows here", pos="center", size="footnotesize", color="mutedtext")

    phage(c, 5.5, 2.4, s=0.4)
