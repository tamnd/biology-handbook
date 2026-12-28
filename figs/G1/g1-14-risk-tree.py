"""G1, Chapter 14, fig:risk-tree. Why a healthy sibling of an affected child of two carriers is a carrier with
chance two thirds. The Punnett square of two carriers gives AA, Aa, Aa and aa in equal quarters. The affected child
is aa; among the three healthy genotypes that remain, two are carriers, so the chance is two in three.
"""

from _g1_14 import CODE, female, male, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-14-risk-tree", size=(w(1), 3.1), aspect="equal",
        alt="A Punnett square for two carrier parents, each with genotype capital A over small a. The father's two"
            " gametes, A and a, head the two columns; the mother's two gametes, A and a, head the two rows. The four"
            " cells are, clockwise from top left: capital A capital A, capital A small a, small a small a, and"
            " capital A small a. The small a small a cell is filled to show the affected child. The three other"
            " cells are the healthy children: one capital A capital A and two capital A small a. A note on the right"
            " reads: a healthy sibling is one of these three, and two of the three carry one small a, so the chance"
            " that a healthy sibling is a carrier is two thirds.")
def risk_tree(c):
    x0, xm, x1 = 1.6, 3.0, 4.4           # column edges
    y0, ym, y1 = 1.6, 3.0, 4.4           # row edges (y1 top)
    cxl, cxr = (x0 + xm) / 2, (xm + x1) / 2
    cyt, cyb = (ym + y1) / 2, (y0 + ym) / 2

    # the affected cell, aa, filled
    c.polygon([(xm, y0), (x1, y0), (x1, ym), (xm, ym)], color=None, fill=tint("accent", 0.2))

    # the grid
    for x in (x0, xm, x1):
        c.segment((x, y0), (x, y1), color="ink", width=1.0)
    for y in (y0, ym, y1):
        c.segment((x0, y), (x1, y), color="ink", width=1.0)

    # gametes at the heads
    c.text((cxl, y1 + 0.3), "A", pos="center", size="small", math=True)
    c.text((cxr, y1 + 0.3), "a", pos="center", size="small", math=True)
    c.text((x0 - 0.3, cyt), "A", pos="center", size="small", math=True)
    c.text((x0 - 0.3, cyb), "a", pos="center", size="small", math=True)
    c.text((cxl, y1 + 0.72), "father", pos="center", size="footnotesize", color="mutedtext")
    c.text((x0 - 0.95, (y0 + y1) / 2), "mother", pos="center", size="footnotesize", color="mutedtext")

    # the four genotypes
    c.text((cxl, cyt), "AA", pos="center", size="small", math=True)
    c.text((cxr, cyt), "Aa", pos="center", size="small", math=True)
    c.text((cxl, cyb), "Aa", pos="center", size="small", math=True)
    c.text((cxr, cyb), "aa", pos="center", size="small", math=True)
    c.text((cxr, y0 - 0.32), "affected", pos="center", size="footnotesize", color="mutedtext")

    # the note on the right
    tx = 5.6
    c.text((tx, 4.3), "A healthy sibling is", pos="right", size="footnotesize")
    c.text((tx, 3.95), "AA, Aa or Aa.", pos="right", size="footnotesize")
    c.text((tx, 3.35), "Two of the three", pos="right", size="footnotesize")
    c.text((tx, 3.0), "carry one a.", pos="right", size="footnotesize")
    c.text((tx, 2.25), "carrier with", pos="right", size="footnotesize")
    c.text((tx, 1.9), "chance", pos="right", size="footnotesize")
    c.text((tx + 1.6, 2.08), r"\dfrac{2}{3}", pos="center", size="normalsize", math=True)
