"""F4, Chapter 7, fig:opening-plate. Leaves of one kind, grouped by length into columns that form a single mound.

A line marks the mean and a bracket reaches one standard deviation to each side. The spread is the news.
"""

from _f4_07 import CODE, axis, leaf, spread, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Many leaves of one kind of plant, grouped into columns by length along a base line, with the shortest"
       " leaves on the left and the longest on the right. Each column is a stack of small leaf shapes, one for each"
       " leaf of that length, and the columns form a single mound, low at the two ends and tallest in the middle. A"
       " solid vertical line marks the mean length under the tallest column. A bracket reaches one step to each"
       " side of the mean and is labelled most leaves lie within one standard deviation of the mean. A note to the"
       " side reads the leaves are all the same kind, grown together, yet no two are the same length, and the"
       " spread is the news.")

COUNTS = [1, 2, 4, 6, 7, 6, 4, 2, 1]
X0, BINW, YB, PITCH = 0.12, 0.38, 0.42, 0.2


@figure("f4-07-opening-plate", size=(w(1), 2.6), alt=ALT)
def opening_plate(c):
    c.view(0, w(1), 0, 2.6)
    right = X0 + len(COUNTS) * BINW
    mean_x = (X0 + right) / 2
    top = YB + max(COUNTS) * PITCH + 0.12
    axis(c, X0 - 0.05, right + 0.05, YB)
    c.segment((mean_x, YB - 0.1), (mean_x, top + 0.12), color="ink", width=1.2)
    for k, n in enumerate(COUNTS):
        for j in range(n):
            leaf(c, X0 + (k + 0.5) * BINW, YB + (j + 0.5) * PITCH, 0.17 + 0.022 * k)
    c.text((mean_x, YB - 0.22), "mean", size="footnotesize")
    c.text((X0 + 0.5 * BINW, YB - 0.22), "short", size="footnotesize", color="mutedtext")
    c.text((X0 + 8.5 * BINW, YB - 0.22), "long", size="footnotesize", color="mutedtext")

    # the bracket reaches one standard deviation of the drawn leaves, about 1.8 columns, to each side of the mean
    reach = spread(COUNTS) * BINW
    c.path([(mean_x - reach, top), (mean_x - reach, top + 0.12), (mean_x + reach, top + 0.12), (mean_x + reach, top)],
           color="accent", width=1.1)
    c.text((mean_x, top + 0.45), "most leaves lie within", size="footnotesize", color="accent")
    c.text((mean_x, top + 0.28), "one standard deviation of the mean", size="footnotesize", color="accent")

    for j, line in enumerate(["all the same kind,", "grown together,", "yet no two are", "the same length:"]):
        c.text((right + 0.2, 1.75 - 0.18 * j), line, pos="right", size="footnotesize", color="mutedtext")
    c.text((right + 0.2, 1.75 - 0.18 * 4.2), "the spread is the news", pos="right", size="footnotesize")
