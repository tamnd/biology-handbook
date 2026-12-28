"""F1, Chapter 16, fig:provenance-chain. How a number travels: born in the primary paper, it moves forward through
reviews to the textbook table you read, and to check it you follow the trail back from the table to the paper that
measured it.
"""

from _f1_16 import CODE, document, paper_with_chart, table, w  # noqa: F401
from bhb.figlib import figure


NODES = [(0.62, ("the primary", "paper")), (1.87, ("a review",)), (3.12, ("a review",)), (4.37, ("a textbook", "table"))]


@figure("f1-16-provenance-chain", size=(w(0.95), 2.3), aspect="equal",
        alt="A chain of four documents left to right, joined by grey forward arrows labelled cited by. On the"
            " far left a primary paper, headed the measurement, drawn with a small chart on it. Next a review"
            " article, then a second review, then on the far right a textbook table, drawn as a plain grid. A"
            " bold arrow runs back along the top from the textbook to the primary paper, labelled the trail"
            " back.")
def provenance_chain(c):
    # the unit of the canvas is one inch
    y, s = 0.88, 0.75
    for i, (x, title) in enumerate(NODES):
        if i == 0:
            paper_with_chart(c, x, y, s)
        elif i == 3:
            table(c, x, y, s)
        else:
            document(c, x, y, s=s)
        for k, line in enumerate(title):
            c.text((x, 0.29 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize")
        if i < 3:
            c.segment((x + 0.38, y), (NODES[i + 1][0] - 0.38, y), color="muted", width=1.1, arrow="->")
            c.text(((x + NODES[i + 1][0]) / 2, y + 0.14), "\\strut cited by", pos="center", size="footnotesize",
                   color="mutedtext")
    first, last = NODES[0][0], NODES[-1][0]
    c.text((first, 1.47), "\\strut the measurement", pos="center", size="footnotesize", color="mutedtext")
    c.text((last, 1.47), "\\strut the number you read", pos="center", size="footnotesize", color="mutedtext")
    # the trail back, a bold arrow from the table to the primary paper along the top
    c.path([(last, 1.6), (last, 1.95), (first, 1.95), (first, 1.6)], color="ink", width=1.6, arrow="->")
    c.text(((first + last) / 2, 2.1), "\\strut the trail back", pos="center", size="footnotesize")
