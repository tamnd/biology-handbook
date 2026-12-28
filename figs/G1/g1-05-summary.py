"""G1, Chapter 5, fig:summary. The chapter's turn in two panels: the wrong idea that a dominant allele is the strong

one, the common one or the better one, against the real idea that an allele only makes a product, so the look of the
heterozygote can be in between, can show both alleles, or can even be missing because the homozygote dies.
"""

from _g1_05 import CODE, PINK, RED, WHITE, blood_cell, mouse, petal_flower, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import tint


def cross_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


@figure("g1-05-summary", size=(w(0.95), 3.3), aspect="equal",
        alt="Two panels. The left panel, headed dominant means strong and marked with a cross, shows a big red flower"
            " beside a tiny white one with the word beats between them, under a line that reads strong, common or"
            " better. The right panel, headed what an allele does and marked with a tick, shows three outcomes: a pink"
            " flower labelled in between, a blood cell carrying both antigens labelled both show, and a crossed-out"
            " mouse labelled one can die. A line below reads: an allele makes a product; strength does not come into"
            " it.")
def summary(c):
    c.segment((5.6, 1.1), (5.6, 6.8), color="light", width=0.8)

    # left panel: the wrong idea
    cross_mark(c, 1.0, 6.4)
    c.text((1.5, 6.4), "dominant = strong", pos="right", size="footnotesize")
    petal_flower(c, 1.9, 4.6, r=0.55, fill=RED)
    c.text((3.3, 4.6), "beats", pos="center", size="footnotesize", color="mutedtext")
    petal_flower(c, 4.5, 4.6, r=0.28, fill=WHITE)
    c.text((3.1, 3.0), "strong, common or better?", pos="center", size="footnotesize", color="mutedtext")

    # right panel: the real idea
    tick_mark(c, 6.4, 6.4)
    c.text((6.9, 6.4), "what an allele does", pos="right", size="footnotesize")
    petal_flower(c, 7.6, 5.0, r=0.4, fill=PINK)
    c.text((8.6, 5.0), "in between", pos="right", size="footnotesize", color="mutedtext")
    blood_cell(c, 7.6, 3.4, r=0.45, a=True, b=True)
    c.text((8.6, 3.4), "both show", pos="right", size="footnotesize", color="mutedtext")
    mouse(c, 7.6, 1.8, s=0.4, fill="light", outline="muted")
    cross_mark(c, 7.6, 1.8, s=0.42, color="accent")
    c.text((8.6, 1.8), "one can die", pos="right", size="footnotesize", color="mutedtext")

    c.text((5.6, 0.5), "an allele makes a product; strength does not come into it", pos="center",
           size="footnotesize")
