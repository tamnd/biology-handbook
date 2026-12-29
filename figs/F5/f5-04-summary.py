"""F5, Chapter 4, fig:f5-04-summary (summary.md). The rule, the growth for each individual, the growth of the whole
population and the curve in time."""

import math

from _f5_04 import CODE, axes, line, logistic, rule, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.58)


@figure("f5-04-summary", size=SIZE,
        alt="Four parts. Top left, the rule: a box named N with a flow in, one influence with a plus and one with a minus,"
            " and the logistic equation. Top right, growth for each individual against N: a line that falls from r to"
            " zero at K. Bottom left, growth of the whole population against N: an arch with its top at half of K. Bottom"
            " right, N against time: an S-shaped curve under the level K, steepest at half of K, with a dashed curve"
            " without a limit.")
def summary(c):
    sheet(c, *SIZE)
    rule(c, 0.1, 2.72, 2.1, 0.44, ("", ["$N$"], "more mothers", "free share"))
    words(c, 1.15, 1.95, "$dN/dt = r N\\,(1 - N/K)$")
    level = [(0.5, "$K/2$"), (1, "$K$")]
    f = axes(c, (0, 1.1), (0, 1.15), (3.05, 2.2, 4.95, 3.1), level, [(1, "$r$")], "", "growth of each individual")
    c.segment(f(0, 1), f(1, 0), color="accent", width=1.3)
    words(c, 5.12, 2.02, "$N$", pos="left")
    f = axes(c, (0, 1.1), (0, 0.3), (0.45, 0.35, 2.2, 1.25), level, [(0.25, "$rK/4$")], "",
             "growth of all together")
    c.path([f(0.5, 0), f(0.5, 0.25), f(0, 0.25)], color="muted", width=0.6, dash="dashed")
    line(c, f, lambda n: n * (1 - n), 0, 1, color="accent", width=1.3)
    words(c, 2.36, 0.17, "$N$", pos="left")
    f = axes(c, (0, 10), (0, 1.15), (3.05, 0.35, 4.95, 1.25), [], level, "", "$N$")
    half = math.log(49)
    c.segment(f(0, 1), f(10, 1), color="muted", width=0.6)
    c.path([f(0, 0.5), f(half, 0.5), f(half, 0)], color="muted", width=0.6, dash="dashed")
    line(c, f, lambda t: 0.02 * math.exp(t), 0, 5, top=1.15, n=500, width=0.9, dash="dashed")
    line(c, f, lambda t: logistic(t, 1.0, 1.0, 0.02), 0, 10, color="accent", width=1.3)
    c.text(f(half, 0), "$t_{1/2}$", pos="below", gap=2.6)
    words(c, 5.12, 0.17, "time", pos="left")
