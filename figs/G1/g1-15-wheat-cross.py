"""G1, Chapter 15, fig:wheat-cross. Nilsson-Ehle's two-gene cross: a dark-red parent with four red alleles crossed
with a white parent with none gives a uniform medium-red first generation, and a second generation that sorts by the
count of red alleles into five shades in the ratio one to four to six to four to one.
"""

import math

from _g1_15 import CODE, bar, shade, w  # noqa: F401
from bhb.figlib import figure


def grain(c, x, y, frac, s=1.0):
    pts = [(x + 0.26 * s * math.cos(math.radians(t)), y + 0.34 * s * math.sin(math.radians(t)))
           for t in range(0, 360, 20)]
    c.spline(pts, color="ink", width=1.0, closed=True, fill=shade(frac))


BASE = 0.8
COUNTS = [1, 4, 6, 4, 1]
FRACS = [1.0, 0.75, 0.5, 0.25, 0.0]
REDS = ["4", "3", "2", "1", "0"]
XS = [2.0, 4.0, 6.0, 8.0, 10.0]


@figure("g1-15-wheat-cross", size=(w(0.95), 3.6), aspect="auto",
        alt="At the top, a cross: a dark-red grain labelled A A B B, four red alleles, a cross sign, a white grain"
            " labelled a a b b, no red alleles, giving an arrow down to a medium-red grain labelled A a B b, two red"
            " alleles, all alike. Below, a bar chart of the second generation with five bars. From left to right the"
            " bars stand for grains with four, three, two, one and zero red alleles; their heights are one, four, six,"
            " four and one out of sixteen; each bar is topped by a grain drawn darker on the left and paler to the"
            " right. Under the bars a line reads 1 dark : 4 : 6 : 4 : 1 white, and the darkest and the whitest each one"
            " in sixteen.")
def wheat_cross(c):
    # top: the cross
    grain(c, 3.0, 7.0, 1.0)
    grain(c, 7.0, 7.0, 0.0)
    c.text((5.0, 7.0), "\u00d7", pos="center", size="large", math=False)
    c.text((3.0, 6.55), "AABB, four red alleles", pos="below", size="footnotesize", color="mutedtext", math=False)
    c.text((7.0, 6.55), "aabb, no red alleles", pos="below", size="footnotesize", color="mutedtext", math=False)

    c.arrow((5.0, 6.6), (5.0, 5.9), color="muted", width=1.0)
    grain(c, 5.0, 5.5, 0.5)
    c.text((5.0, 5.05), "AaBb, two red alleles, all alike", pos="below", size="footnotesize",
           color="mutedtext", math=False)

    # below: the second-generation classes
    for x, n, frac in zip(XS, COUNTS, FRACS):
        h = 0.5 * n
        bar(c, x, BASE, BASE + h, 0.7, fill=shade(frac), edge="ink")
        grain(c, x, BASE + h + 0.42, frac, s=0.8)
    c.segment((1.1, BASE), (10.9, BASE), color="ink", width=1.0)
    for x, r, n in zip(XS, REDS, COUNTS):
        c.text((x, 0.65), f"{r} red", pos="below", size="footnotesize", color="mutedtext")
        c.text((x, 0.3), f"{n}/16", pos="below", size="footnotesize", color="mutedtext", math=False)
    c.text((6.0, -0.2), "1 dark : 4 : 6 : 4 : 1 white; the darkest and the whitest each one in sixteen",
           pos="below", size="footnotesize", math=False)
