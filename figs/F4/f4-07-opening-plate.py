"""F4, Chapter 7, fig:opening-plate. Leaves of one kind, grouped by length into columns that form a single mound.

A line marks the mean and a bracket reaches one standard deviation to each side. The spread is the news.
"""

from _f4_07 import CODE, axis, leaf, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Many leaves of one kind of plant, grouped into columns by length along a base line, with the shortest"
       " leaves on the left and the longest on the right. Each column is a stack of small leaf shapes, one for each"
       " leaf of that length, and the columns form a single mound, low at the two ends and tallest in the middle. A"
       " solid vertical line marks the mean length under the tallest column. A bracket reaches one step to each"
       " side of the mean and is labelled most leaves lie within one standard deviation of the mean. A note to the"
       " side reads the leaves are all the same kind, grown together, yet no two are the same length, and the"
       " spread is the news.")

COUNTS = [1, 2, 4, 6, 7, 6, 4, 2, 1]
X0, BINW, YB = 0.8, 0.95, 0.8


@figure("f4-07-opening-plate", size=(w(0.96), 3.0), aspect="auto", alt=ALT)
def opening_plate(c):
    axis(c, X0 - 0.2, X0 + len(COUNTS) * BINW + 0.2, YB)
    centres = []
    for k, n in enumerate(COUNTS):
        cx = X0 + (k + 0.5) * BINW
        centres.append(cx)
        for j in range(n):
            leaf(c, cx, YB + 0.06 + j * 0.52, h=0.5)
    mean_x = centres[4]
    c.segment((mean_x, YB), (mean_x, YB + 4.2), color="ink", width=1.2)
    c.text((mean_x, YB + 4.3), "mean", pos="above", size="footnotesize")
    left_x, right_x = centres[3], centres[5]
    yb = YB + 4.0
    c.path([(left_x, yb), (left_x, yb + 0.16), (right_x, yb + 0.16), (right_x, yb)],
           color="accent", width=1.0)
    c.text((X0 + 0.5 * BINW, YB - 0.35), "short", pos="below", size="scriptsize", color="mutedtext")
    c.text((X0 + 8.5 * BINW, YB - 0.35), "long", pos="below", size="scriptsize", color="mutedtext")
    c.text((mean_x, yb + 0.3), "most leaves within one standard deviation",
           pos="above", size="scriptsize", color="accent")
    c.text((X0 + 9.3 * BINW, YB + 3.0), "same kind, grown", pos="right", size="scriptsize", color="mutedtext")
    c.text((X0 + 9.3 * BINW, YB + 2.6), "together, yet no two", pos="right", size="scriptsize", color="mutedtext")
    c.text((X0 + 9.3 * BINW, YB + 2.2), "the same length", pos="right", size="scriptsize", color="mutedtext")
