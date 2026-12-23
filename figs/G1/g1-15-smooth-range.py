"""G1, Chapter 15, fig:smooth-range. Two kinds of trait side by side: a discrete trait in two sharp classes, and a
quantitative trait that spreads in a smooth bell-shaped range with a curve drawn over the bars.
"""

import math

from _g1_15 import CODE, bar, gauss, w  # noqa: F401
from bhb.figlib import figure, tint

BASE = 1.0
FILL = tint("ink", 0.35)


@figure("g1-15-smooth-range", size=(w(0.95), 2.9), aspect="auto",
        alt="Two charts side by side. The left chart, titled a discrete trait, has two tall bars only, a wide one"
            " labelled round and a short one about a third as tall labelled wrinkled, with a clear gap between them."
            " The right chart, titled a quantitative trait, has many narrow bars of a measured trait such as height"
            " along the bottom; the bars rise to a peak in the middle and fall away on both sides, and a smooth"
            " bell-shaped curve is drawn over them. A note under the right chart reads no gaps, no classes, most values"
            " near the middle.")
def smooth_range(c):
    # left: a discrete trait, two sharp classes
    c.text((2.0, 3.7), "a discrete trait", pos="center", size="footnotesize")
    bar(c, 1.3, BASE, BASE + 2.1, 0.7, fill=FILL, edge="ink")
    bar(c, 2.7, BASE, BASE + 0.7, 0.7, fill=FILL, edge="ink")
    c.segment((0.5, BASE), (3.5, BASE), color="ink", width=1.0)
    c.text((1.3, 0.85), "round", pos="below", size="footnotesize", color="mutedtext")
    c.text((2.7, 0.85), "wrinkled", pos="below", size="footnotesize", color="mutedtext")

    # right: a quantitative trait, a smooth spread with a bell curve over it
    c.text((7.7, 3.7), "a quantitative trait", pos="center", size="footnotesize")
    peak, mean, sd = 2.2, 7.7, 1.15
    xs = [5.6 + 0.3 * k for k in range(15)]
    for x in xs:
        h = peak * math.exp(-0.5 * ((x - mean) / sd) ** 2)
        bar(c, x, BASE, BASE + h, 0.26, fill=FILL, edge="light")
    curve = [(x, BASE + y) for x, y in gauss(5.4, 10.0, mean, sd, peak)]
    c.spline(curve, color="ink", width=1.4)
    c.segment((5.3, BASE), (10.1, BASE), color="ink", width=1.0)
    c.text((7.7, 0.85), "height", pos="below", size="footnotesize", color="mutedtext")
    c.text((7.7, 0.35), "no gaps, no classes, most values near the middle", pos="center",
           size="footnotesize", color="mutedtext")
