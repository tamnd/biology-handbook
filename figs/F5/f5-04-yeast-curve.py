"""F5, Chapter 4, fig:f5-04-yeast-curve (04-the-s-shaped-curve.md). Carlson's readings, the solution of the logistic
equation and growth without a limit."""

import math

from _f5_04 import CODE, axes, line, logistic, marks, sheet, w, words, yeast  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.1)
R, K, N0 = 0.53, 665, 9.6


@figure("f5-04-yeast-curve", size=SIZE,
        alt="A graph of yeast against hours, from 0 to 18 and from 0 to 800. Nineteen dots rise slowly, then fast, then"
            " level off near 660. An S-shaped line runs close to the dots. Thin lines mark the ceiling K, 665, and half"
            " of K, 333, at hour 8.0, where growth is fastest. A dashed line, growth without a limit, leaves the dots"
            " after hour 4 and runs out of the graph at the top near hour 8.3.")
def curve(c):
    sheet(c, *SIZE)
    f = axes(c, (0, 18), (0, 800), (0.55, 0.5, 4.95, 2.65), marks(*range(0, 19, 2)), marks(0, 200, 400, 600, 800),
             "hours", "amount of yeast")
    half = math.log((K - N0) / N0) / R
    c.segment(f(0, K), f(18, K), color="muted", width=0.6)
    c.path([f(0, K / 2), f(half, K / 2), f(half, 0)], color="muted", width=0.6)
    line(c, f, lambda t: N0 * math.exp(R * t), 0, 9, top=800, n=900, color="ink", width=0.9, dash="dashed")
    line(c, f, lambda t: logistic(t, R, K, N0), 0, 18, color="accent", width=1.3)
    for t, n in zip(*yeast()):
        c.point(f(t, n), r=1.6)
    words(c, *f(7.6, 740), "growth without a limit", pos="left")
    words(c, *f(18, 716), "$K = 665$", pos="left")
    words(c, *f(0.25, K / 2 + 48), "half of $K$", pos="right")
    words(c, *f(8.7, K / 2 - 20), "fastest growth", pos="right")
