"""G1, Chapter 13, fig:summary. The turn of the chapter as a decision chart. You cross the parents both ways and

compare. If the two agree, the gene is an ordinary one on a chromosome, read with a Punnett square. If the two
disagree, one of four patterns outside Mendel's rules is at work, and the shape of the disagreement names it.
"""

from _g1_13 import CODE, w  # noqa: F401
from bhb.figlib import figure


def box(c, cx, cy, half_w, half_h, lines, fill="white", color="ink"):
    c.rounded_rect(cx - half_w, cy - half_h, cx + half_w, cy + half_h, 0.12, color=color, width=1.0, fill=fill)
    n = len(lines)
    for k, line in enumerate(lines):
        c.text((cx, cy + (n - 1) * 0.19 - k * 0.38), line, pos="center", size="footnotesize")


@figure("g1-13-summary", size=(w(0.95), 3.55), aspect="equal",
        alt="A decision chart. At the top a box reads: cross the parents both ways and compare. One arrow, marked the"
            " two agree, leads to a box reading an ordinary gene on a chromosome, read it with a Punnett square. A"
            " second arrow, marked the two disagree, leads to a fan of four boxes: a gene outside the nucleus,"
            " inherited through the mother; the mother's genotype sets the phenotype, one generation behind; the"
            " parent of origin sets how the gene acts, which is imprinting; and the gene rigs the fair split, a"
            " selfish element. A line below reads: the reciprocal cross finds the direction; its shape names the"
            " cause.")
def summary(c):
    box(c, 5.6, 7.1, 3.3, 0.32, ["cross the parents both ways and compare"], fill="light")

    # the two agree: an ordinary gene
    c.arrow((3.2, 6.78), (2.3, 5.72), color="muted", width=1.0)
    c.text((2.4, 6.35), "the two agree", pos="left", size="footnotesize", color="mutedtext")
    box(c, 2.15, 4.8, 1.75, 0.9, ["an ordinary gene", "on a chromosome;", "read it with a", "Punnett square"])

    # the two disagree: a fan of four patterns
    c.text((5.1, 6.35), "the two disagree", pos="right", size="footnotesize")
    boxes = [
        (5.4, ["a gene outside the nucleus,", "inherited through the mother"]),
        (4.2, ["the mother's genotype sets the", "phenotype, one generation behind"]),
        (3.0, ["the parent of origin sets how", "the gene acts (imprinting)"]),
        (1.8, ["the gene rigs the fair split", "(a selfish element)"]),
    ]
    c.segment((4.85, 6.78), (4.85, 1.8), color="ink", width=1.0)
    for cy, lines in boxes:
        c.arrow((4.85, cy), (5.45, cy), color="ink", width=1.0)
        box(c, 8.4, cy, 2.9, 0.47, lines)

    c.text((5.6, 0.95), "the reciprocal cross finds the direction; its shape names the cause", pos="center",
           size="footnotesize")
