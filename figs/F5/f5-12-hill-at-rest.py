"""F5, Chapter 12, fig:f5-12-hill-at-rest. The shares of the counts at rest, eq:f5-12-poisson, for two means."""

import math

from _f5_12 import CODE, plot, poisson, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("f5-12-hill-at-rest", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Two bar graphs of the share of the cells against the number of messages in a cell. Panel a, mean 4: the bars at 3 and 4 are highest, at 0.195, and the bar at 0 is 0.018. Panel b, mean 40: a hill around 40 with a height of 0.063. A line above each hill marks one standard deviation to each side: 2 to 6 in panel a, about 34 to 46 in panel b.")
def hill_at_rest(a, b):
    for c, mean, last, xt, top, yt in ((a, 4, 12, (0, 4, 8, 12), 0.25, (0, 0.05, 0.1, 0.15, 0.2)),
                                       (b, 40, 80, (0, 20, 40, 60, 80), 0.08, (0, 0.02, 0.04, 0.06))):
        c.view(0, 2.5, 0, 2.3)
        f = plot(c, (-0.5, last + 0.5), (0, top), (0.4, 0.42, 2.36, 1.98), xt, yt, "messages in a cell",
                 "share of the cells")
        for n in range(last + 1):
            v = poisson(mean, n)
            if v > 1e-5:
                c.polygon([f(n - 0.42, 0), f(n + 0.42, 0), f(n + 0.42, v), f(n - 0.42, v)], fill=tint("accent", 0.4),
                          color="ink" if last < 20 else None, width=0.5)
        sd = math.sqrt(mean)
        y = 1.08 * poisson(mean, mean)
        c.segment(f(mean - sd, y), f(mean + sd, y), color="ink", width=1.0)
        for s in (-1, 1):
            p = f(mean + s * sd, y)
            c.segment((p[0], p[1] - 0.045), (p[0], p[1] + 0.045), color="ink", width=1.0)
        p = f(mean + sd, y)
        words(c, p[0] + 0.08, p[1], "1 SD each side", pos="right")
        c.caption = f"mean {mean}"
