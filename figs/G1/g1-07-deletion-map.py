"""G1, Chapter 7, fig:deletion-map. Deletion mapping of the rII region (redrawn and simplified from Benzer's map,

which cut the region into many more segments). A graded set of overlapping deletions divides rII into numbered
segments. A new point mutant gives wild-type recombinants with the deletions that do not reach its site, and none
with those that remove it, so the pattern pins its site to one segment in a handful of crosses.
"""

from _g1_07 import CODE, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 1.0, 11.0
NSEG = 7
SEG = (X1 - X0) / NSEG


def seg_x(k):
    """The left and right x of segment k (1-indexed)."""
    return X0 + (k - 1) * SEG, X0 + k * SEG


# each deletion as (first segment, last segment)
DELETIONS = [(1, 2), (1, 3), (1, 5), (5, 7), (6, 7), (7, 7)]
DEL_Y = [5.6, 5.1, 4.6, 4.1, 3.6, 3.1]
MUT_SEG = 5


@figure("g1-07-deletion-map", size=(w(1), 3.6), aspect="auto",
        alt="At the top, a long bar for the rII region, divided by a central line into rIIA on the left and rIIB on"
            " the right, with a brace above reading rII. The bar is divided by faint vertical lines into seven"
            " numbered segments, 1 to 7 from left to right. Below the bar is a stack of six horizontal bars, the"
            " deletions, each spanning a different run of segments: segments 1 to 2, then 1 to 3, then 1 to 5, then 5"
            " to 7, then 6 to 7, then 7 alone. Each deletion bar is drawn under the segments it removes. At the"
            " bottom, a short arrow points up to segment 5, labelled a new mutant placed here, with a note: it gives"
            " wild-type recombinants with every deletion except the two that remove segment 5. A key reads a mutant"
            " inside a deletion gives no wild-type recombinant.")
def deletion_map(c):
    # the rII bar, divided into segments
    c.rounded_rect(X0, 6.6, X1, 7.0, 0.08, color="ink", width=1.0)
    for k in range(1, NSEG):
        x = X0 + k * SEG
        c.segment((x, 6.6), (x, 7.0), color="light", width=0.7)
    for k in range(1, NSEG + 1):
        a, b = seg_x(k)
        c.text(((a + b) / 2, 6.8), str(k), pos="center", size="footnotesize")
    # the cistron divider between segment 3 and 4
    xd = X0 + 3 * SEG
    c.segment((xd, 6.4), (xd, 7.0), color="muted", width=1.2)
    c.text((X0 + 1.5 * SEG, 6.3), "rIIA", pos="center", size="footnotesize", color="mutedtext")
    c.text((X0 + 5 * SEG, 6.3), "rIIB", pos="center", size="footnotesize", color="mutedtext")
    c.brace((X0, 7.1), (X1, 7.1), "rII", size="footnotesize")

    # guide line down segment 5
    a5, b5 = seg_x(MUT_SEG)
    xm = (a5 + b5) / 2
    c.path([(xm, 2.6), (xm, 6.6)], color="light", width=0.8, dash="dashed")

    # the deletions
    for (s0, s1), y in zip(DELETIONS, DEL_Y):
        xa = seg_x(s0)[0]
        xb = seg_x(s1)[1]
        c.segment((xa, y), (xb, y), color="muted", width=3.0)
        c.text((xa - 0.25, y), "D" + str(DEL_Y.index(y) + 1), pos="left", size="footnotesize", color="mutedtext")

    # the new mutant
    c.arrow((xm, 2.35), (xm, 2.95), color="ink", width=1.0)
    c.text((xm, 1.95), "a new mutant placed here", pos="center", size="footnotesize")
    c.text((6.0, 1.45), "wild-type recombinants with every deletion except the two that remove segment 5",
           pos="center", size="footnotesize", color="mutedtext")
    c.text((6.0, 0.7), "a mutant inside a deletion gives no wild-type recombinant", pos="center",
           size="footnotesize", color="mutedtext")
