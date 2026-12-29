"""F5, Chapter 2, fig:f5-02-crane-line (02-the-same-factor-each-year.md). The counts of 66 winters on a logarithmic
axis, the rule with one factor from 1941 to 2003, its forecast to 2025, and the survey of 2025."""

import math

from _f5_02 import CODE, axes, cranes, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.0)
LAM = (194 / 16) ** (1 / 62)


@figure("f5-02-crane-line", size=SIZE,
        alt="Sixty-six dots scatter about a straight line on a logarithmic axis. After 2003 the line is dashed and"
            " reaches 470 birds in 2025, a little below an open square with a bar at 540.")
def line(c):
    sheet(c, *SIZE)
    f = axes(c, (1935, 2030), (10, 1000), (0.62, 0.5, 4.95, 2.5), [(t, str(t)) for t in (1940, 1960, 1980, 2000, 2020)],
             [(10, "10"), (30, "30"), (100, "100"), (300, "300"), (1000, "1,000")], "winter", "birds in the flock",
             fy=math.log)
    c.path([f(1941, 16), f(2003, 194)], color="accent", width=1.3)
    c.path([f(2003, 194), f(2025, 194 * LAM ** 22)], color="accent", width=1.3, dash="dashed")
    for t, n in zip(*cranes()):
        c.point(f(t, n), r=1.4)
    x, lo = f(2025, 483)
    hi = f(2025, 609)[1]
    c.segment((x, lo), (x, hi), width=0.8)
    for y in (lo, hi):
        c.segment((x - 0.04, y), (x + 0.04, y), width=0.8)
    y = f(2025, 540)[1]
    c.polygon([(x - 0.035, y - 0.035), (x + 0.035, y - 0.035), (x + 0.035, y + 0.035), (x - 0.035, y + 0.035)],
              fill="white", color="ink", width=0.8)
    words(c, x - 0.1, y + 0.08, "survey 2025", pos="left")
    words(c, *f(1980, 42), "times 1.041 each year", pos="right", color="accent")
    words(c, *f(2010, 165), "forecast", pos="right", color="accent")
