"""F7, Chapter 9, fig:f7-09-thirty-rounds. The rule (1 + p)^n on a plain axis and on an axis that multiplies."""

import math

import numpy as np
from _f7_09 import CODE, frame, inch, say  # noqa: F401
from bhb.figlib import figure

H = 2.2
P = ((1.0, "series1", "solid"), (0.9, "series2", "dashed"))


@figure(
    "f7-09-thirty-rounds",
    size=(5.33, 2.95),
    alt=(
        "Two graphs of the number of molecules against the round from 0 to 30, for p equal to 1 and p equal to 0.9. Panel a "
        "has a plain axis up to a thousand million: both curves lie flat until about round 24, then the first shoots up to "
        "1.07 thousand million and the second reaches 0.23. Panel b has an axis on which each mark is a hundred times the "
        "one before: both are straight lines that slowly part, and end at 1.07 thousand million and 230 million."
    ))
def thirty(c):
    inch(c)
    n = np.linspace(0, 30, 121)
    a = frame(c, 0, 0, 2.05, H, (0, 31), (0, 1.12), (0, 10, 20, 30), (0, 0.5, 1.0))
    b = frame(c, 2.95, 0, 2.05, H, (0, 31), (0, 9.5), (0, 10, 20, 30), (0, 2, 4, 6, 8), yform=lambda v: "1" if v == 0 else f"10^{{{v}}}")
    for p, color, dash in P:
        c.polyline([a(k, (1 + p) ** k / 1e9) for k in n], color=color, width=1.5, dash=dash)
        c.polyline([b(k, k * math.log10(1 + p)) for k in n], color=color, width=1.5, dash=dash)
        for at, v in ((a, (1 + p) ** 30 / 1e9), (b, 30 * math.log10(1 + p))):
            c.point(at(30, v), color=color, r=2.4)
    c.text(a(27.2, 0.95), "$p = 1$", pos="left", color="series1")
    c.text(a(23.5, 0.17), "$p = 0.9$", pos="left", color="series2")
    c.text(b(20, 7.1), "$p = 1$", pos="left", color="series1")
    c.text(b(22.5, 5.1), "$p = 0.9$", pos="right", color="series2")
    say(c, 1.02, -0.36, "round")
    say(c, 3.97, -0.36, "round")
    say(c, -0.3, H + 0.18, "(a) thousand million", pos="right", gap=0)
    say(c, 2.62, H + 0.18, "(b) molecules", pos="right", gap=0)
