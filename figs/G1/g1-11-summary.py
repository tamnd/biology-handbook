"""G1, Chapter 11, fig:summary. The chapter's turn in two panels: the wrong idea that a need calls forth the
mutation, against the real picture, in which mutation happens on its own at a rate, a mutagen adds to that rate, and
the father's years add more, with no aim at any need.
"""

from _g1_11 import CODE, dna_row, w  # noqa: F401
from bhb.figlib import figure, tint


def cross_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


def rising_line(c, x, y, w_=0.9, h=0.6):
    c.segment((x, y), (x, y + h), color="muted", width=0.8)
    c.segment((x, y), (x + w_, y), color="muted", width=0.8)
    c.segment((x, y + 0.12), (x + w_, y + h), color="accent", width=1.2)


@figure("g1-11-summary", size=(w(0.95), 3.1), aspect="equal",
        alt="Two panels. The left panel, headed mutation aims at a need and marked with a cross, shows an arrow"
            " from a dark bottle labelled need to a DNA strand with one changed letter, above a line that reads"
            " need calls the change. The right panel, headed how mutation really works and marked with a tick,"
            " shows three things, one below the other: a DNA strand with one changed letter labelled a point"
            " mutation, a rising dose line labelled a mutagen adds to the rate, and a rising age line labelled"
            " the father's years add more. A line below reads: mutation happens on its own, at a rate, without"
            " aiming.")
def summary(c):
    c.segment((5.4, 3.0), (5.4, 6.8), color="light", width=0.8)

    # left panel: the wrong idea
    cross_mark(c, 0.8, 6.5)
    c.text((1.2, 6.5), "mutation aims at a need", pos="right", size="footnotesize")
    # poison bottle
    c.polygon([(1.2, 4.6), (2.0, 4.6), (2.0, 5.3), (1.75, 5.5), (1.45, 5.5), (1.2, 5.3)],
              fill=tint("ink", 0.2), color="ink", width=1.0)
    c.text((1.6, 4.4), "need", pos="below", size="footnotesize", color="mutedtext")
    dna_row(c, 3.0, 5.0, ["A", "C", "G"], changed=1)
    c.arrow((2.15, 5.0), (2.8, 5.0), color="accent", width=1.0)
    c.text((2.6, 3.7), "need calls the change", pos="center", size="footnotesize", color="mutedtext")

    # right panel: the real picture
    tick_mark(c, 5.8, 6.5)
    c.text((6.2, 6.5), "how mutation really works", pos="right", size="footnotesize")
    dna_row(c, 5.9, 5.5, ["A", "C", "G"], changed=1)
    c.text((7.3, 5.5), "a point mutation", pos="right", size="footnotesize", color="mutedtext")
    rising_line(c, 5.9, 4.25)
    c.text((7.3, 4.5), "a mutagen adds to the rate", pos="right", size="footnotesize", color="mutedtext")
    rising_line(c, 5.9, 3.25)
    c.text((7.3, 3.5), "the father's years add more", pos="right", size="footnotesize", color="mutedtext")

    c.text((5.4, 2.5), "mutation happens on its own, at a rate, without aiming", pos="center",
           size="footnotesize")
