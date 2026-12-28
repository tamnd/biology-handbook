"""G1, Chapter 1, fig:bean-spread. Selection within one pure line and across the whole mixture. Inside a line the

offspring of the light and the heavy ends return to the same mean; across the mixture, sowing the heaviest raises it.
"""

from _g1_01 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint


LEFT = [(1.0, 0.3), (1.55, 0.6), (2.1, 1.0), (2.65, 1.35), (3.2, 1.0), (3.75, 0.6), (4.3, 0.3)]
RIGHT = [(6.4, 0.45), (6.95, 0.75), (7.5, 1.0), (8.05, 1.15), (8.6, 1.1), (9.15, 0.9), (9.7, 0.65), (10.25, 0.4)]
BASE = 1.0
FILL = tint("ink", 0.35)


@figure("g1-01-bean-spread", size=(w(0.95), 2.9), aspect="auto",
        alt="Two bar charts of bean weight. Left chart, titled one pure line: a single bell-shaped spread of weights."
            " The lightest beans and the heaviest beans of this line are marked at the two ends and sown separately;"
            " a note says the offspring of both the light end and the heavy end return to the same line mean, shown"
            " as one dashed line. Right chart, titled the whole mixture: a broad spread made of several overlapping"
            " bells; selecting the heaviest beans and sowing them shifts the mean to the right, shown by an arrow,"
            " because it gathers the heavier lines.")
def bean_spread(c):
    # left chart: one pure line
    c.text((2.65, 3.55), "one pure line", pos="center", size="footnotesize")
    for x, h in LEFT:
        bar(c, x, BASE, BASE + h, 0.5, fill=FILL, edge="ink")
    c.segment((0.6, BASE), (4.8, BASE), color="ink", width=1.0)
    c.segment((2.65, BASE), (2.65, 2.9), color="ink", width=0.9, dash="dashed")
    c.text((2.65, 3.05), "line mean", pos="above", size="footnotesize", color="mutedtext")
    c.text((1.0, 0.9), "light", pos="below", size="footnotesize", color="mutedtext")
    c.text((4.3, 0.9), "heavy", pos="below", size="footnotesize", color="mutedtext")
    c.text((2.65, 0.32), "both ends give the same mean", pos="center", size="footnotesize", color="mutedtext")

    # right chart: the whole mixture
    c.text((8.3, 3.55), "the whole mixture", pos="center", size="footnotesize")
    for x, h in RIGHT:
        bar(c, x, BASE, BASE + h, 0.5, fill=FILL, edge="ink")
    c.segment((6.0, BASE), (10.6, BASE), color="ink", width=1.0)
    c.segment((8.27, BASE), (8.27, 2.6), color="ink", width=0.9, dash="dashed")
    c.arrow((8.27, 2.48), (9.5, 2.48), color="ink", width=1.0)
    c.text((8.88, 2.62), "select heaviest", pos="above", size="footnotesize")
    c.segment((9.5, BASE), (9.5, 2.6), color="ink", width=0.9, dash="dashed")
    c.text((8.0, 0.9), "mean", pos="below", size="footnotesize", color="mutedtext")
    c.text((9.7, 0.9), "new mean", pos="below", size="footnotesize", color="mutedtext")

    c.text((2.65, -0.1), "bean weight", pos="below", size="footnotesize", color="mutedtext")
    c.text((8.3, -0.1), "bean weight", pos="below", size="footnotesize", color="mutedtext")
