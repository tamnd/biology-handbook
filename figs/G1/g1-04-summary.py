"""G1, Chapter 4, fig:summary. The chapter's turn in two panels: Mendel's factors as free tokens that obey rules
nobody could see, against the same factors pinned to chromosomes, where the pairing and parting of homologues in
meiosis is the rule made visible.
"""

from _g1_04 import CODE, allele_dot, chromo, w  # noqa: F401
from bhb.figlib import figure


def token(c, x, y, letter):
    c.circle((x, y), 0.26, color="ink", width=1.0, fill="white")
    c.text((x, y), letter, pos="center", size="footnotesize")


def cross_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


@figure("g1-04-summary", size=(w(0.95), 3.2), aspect="auto",
        alt="Two panels contrasting two pictures of heredity. The left panel, headed factors alone and marked with a"
            " cross, shows two tokens A and a floating free, with an arrow splitting them into two gametes, under the"
            " words a rule nobody could see. The right panel, headed factors on chromosomes and marked with a tick,"
            " shows a pair of homologous chromosomes, one carrying A and one carrying a, pulled apart by meiosis into"
            " two gametes, one with the A chromosome and one with the a chromosome. A line of text below reads: the"
            " factors are places on chromosomes, and meiosis is the rule made visible.")
def summary(c):
    c.segment((6.0, 0.8), (6.0, 6.6), color="light", width=0.8)

    # left panel: factors alone, the abstract rule
    cross_mark(c, 1.0, 6.2)
    c.text((1.5, 6.2), "factors alone", pos="right", size="footnotesize")
    token(c, 2.3, 4.8, "A")
    token(c, 3.3, 4.8, "a")
    c.arrow((2.5, 4.3), (2.0, 3.4), color="muted", width=0.9)
    c.arrow((3.1, 4.3), (3.6, 3.4), color="muted", width=0.9)
    token(c, 2.0, 3.0, "A")
    token(c, 3.6, 3.0, "a")
    c.text((2.8, 2.2), "a rule nobody could see", pos="center", size="footnotesize", color="mutedtext")

    # right panel: factors on chromosomes, the rule made visible
    tick_mark(c, 7.0, 6.2)
    c.text((7.5, 6.2), "factors on chromosomes", pos="right", size="footnotesize")
    chromo(c, 8.4, 4.8, length=0.8, half_width=0.09, colour="ink")
    allele_dot(c, 8.4, 4.9, colour="accent", filled=True)
    chromo(c, 9.2, 4.8, length=0.8, half_width=0.09, colour="ink")
    allele_dot(c, 9.2, 4.9, colour="white", filled=False)
    c.arrow((8.4, 4.1), (7.9, 3.3), color="muted", width=0.9)
    c.arrow((9.2, 4.1), (9.7, 3.3), color="muted", width=0.9)
    chromo(c, 7.9, 2.9, length=0.8, half_width=0.09, colour="ink")
    allele_dot(c, 7.9, 3.0, colour="accent", filled=True)
    chromo(c, 9.7, 2.9, length=0.8, half_width=0.09, colour="ink")
    allele_dot(c, 9.7, 3.0, colour="white", filled=False)
    c.text((8.8, 2.1), "meiosis pulls them apart", pos="center", size="footnotesize", color="mutedtext")

    c.text((6.0, 0.5), "the factors are places on chromosomes, and meiosis is the rule made visible",
           pos="center", size="footnotesize")
