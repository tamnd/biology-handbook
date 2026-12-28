"""G1, Chapter 14, fig:chapter-map. The path of the chapter: from the symbols of a pedigree, through the four
single-gene patterns, to the reading of a risk. Six stops along a line, each with a small icon.
"""

from _g1_14 import CODE, female, male, w  # noqa: F401
from bhb.figlib import figure

STOPS = [(1.3, "the", "symbols"), (3.0, "autosomal", "dominant"), (4.7, "autosomal", "recessive"),
         (6.4, "genes on", "the X"), (8.1, "telling them", "apart"), (9.8, "a", "risk")]


@figure("g1-14-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A path with six stops in a line, left to right, each with a small icon and a label. The symbols: a"
            " small square beside a small circle. Autosomal dominant: a filled square with a line down to a filled"
            " square below, showing the trait in each generation. Autosomal recessive: two open parents with a line"
            " down to one filled child. Genes on the X: a filled square beside a dotted carrier circle. Telling them"
            " apart: four tiny symbols in a square grid. A risk: the fraction two thirds. A line joins the six"
            " stops in order.")
def chapter_map(c):
    y = 3.4
    c.segment((STOPS[0][0], y), (STOPS[-1][0], y), color="muted", width=1.2)
    for x, w1, w2 in STOPS:
        c.point((x, y), color="ink", r=2.2)
        c.text((x, y - 0.18), w1, pos="below", size="footnotesize")
        c.text((x, y - 0.56), w2, pos="below", size="footnotesize")

    s = 0.5
    # 1 symbols
    male(c, STOPS[0][0] - 0.3, y + 0.9, s=s)
    female(c, STOPS[0][0] + 0.3, y + 0.9, s=s)
    # 2 autosomal dominant: a chain of affected
    x = STOPS[1][0]
    male(c, x, y + 1.35, affected=True, s=s)
    c.segment((x, y + 1.18), (x, y + 0.62), color="ink", width=0.9)
    male(c, x, y + 0.45, affected=True, s=s)
    # 3 autosomal recessive: two open parents, one filled child
    x = STOPS[2][0]
    male(c, x - 0.3, y + 1.3, s=s)
    female(c, x + 0.3, y + 1.3, s=s)
    c.segment((x - 0.14, y + 1.3), (x + 0.14, y + 1.3), color="ink", width=0.9)
    c.segment((x, y + 1.3), (x, y + 0.62), color="ink", width=0.9)
    male(c, x, y + 0.45, affected=True, s=s)
    # 4 genes on the X
    x = STOPS[3][0]
    male(c, x - 0.3, y + 0.9, affected=True, s=s)
    female(c, x + 0.3, y + 0.9, carrier=True, s=s)
    # 5 telling apart: four tiny symbols in a grid
    x = STOPS[4][0]
    male(c, x - 0.28, y + 1.18, s=s * 0.8)
    female(c, x + 0.28, y + 1.18, s=s * 0.8)
    female(c, x - 0.28, y + 0.6, affected=True, s=s * 0.8)
    male(c, x + 0.28, y + 0.6, s=s * 0.8)
    # 6 a risk
    c.text((STOPS[5][0], y + 0.85), r"\dfrac{2}{3}", pos="center", size="normalsize", math=True)
