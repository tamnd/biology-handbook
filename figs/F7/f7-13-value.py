"""F7, Chapter 13, fig:f7-13-value. A library of 1,000 antibodies after one test, and the value of a yes (made-up numbers)."""

import numpy as np
from _f7_13 import CODE, box, frame, head, inch, lines, say
from bhb.figlib import figure, tint


def value(q, s, f):
    return s * q / (s * q + f * (1 - q))


@figure(
    "f7-13-value",
    size=(5.29, 3.1),
    alt=(
        "(a) 100 squares, each for ten bottles. 40 are good, 36 of these pass and 4 do not. 60 are bad, 12 of these pass "
        "and 48 do not. (b) The value of a yes against the good share before the test, both from 0 to 1. The curve of "
        "the first test passes 0.1, 0.33 and 0.4, 0.75. An arrow leads from there to the curve of the second test at 0.75, 0.96."
    ))
def worth(c):
    inch(c)
    head(c, 0, 2.38, "(a)~the library", pos="right", gap=0)
    d = 0.19
    for k in range(100):
        col, row = k % 10, k // 10
        good = row < 4
        on = k < 36 if good else 40 <= k < 52
        hue = "series1" if good else "series2"
        x, y = d * col, 2.02 - d * row - (0.08 if not good else 0)
        box(c, x, y, x + 0.8 * d, y + 0.8 * d, fill=hue if on else tint(hue, 0.88), color=hue, width=0.5)
    say(c, 0, -0.03, "dark: a yes", pos="right", gap=0)
    say(c, 0, -0.27, "blue: good, orange: bad", pos="right", gap=0)
    head(c, 2.6, 2.38, "(b)~what a yes is worth", pos="right", gap=0)
    at = frame(c, 2.72, 0.33, 2.4, 1.8, (0, 1), (0, 1), xticks=(0, 0.1, 0.4, 0.75, 1), yticks=(0, 0.33, 0.75, 1), xform=lambda v: f"${v}$", yform=lambda v: f"${v}$")
    q = np.linspace(0, 1, 80)
    c.spline([at(u, value(u, 0.9, 0.2)) for u in q], color="series1", width=1.6)
    c.spline([at(u, value(u, 0.8, 0.1)) for u in q], color="ink", width=1.6)
    v = value(0.4, 0.9, 0.2)
    c.polyline([at(0.1, 0), at(0.1, value(0.1, 0.9, 0.2)), at(0, value(0.1, 0.9, 0.2))], color="muted", width=0.8, dash="dashed")
    c.polyline([at(0.4, 0), at(0.4, v)], color="series1", width=1.1, dash="dashed")
    c.polyline([at(0.4, v), at(0.75, v)], color="ink", width=1.1, dash="dashed")
    c.arrow(at(0.75, v), at(0.75, value(0.75, 0.8, 0.1) - 0.02), color="ink", width=1.3)
    c.circle(at(0.1, value(0.1, 0.9, 0.2)), 0.04, fill="series1", color=None)
    c.circle(at(0.4, v), 0.045, fill="series1", color=None)
    c.circle(at(0.75, value(0.75, 0.8, 0.1)), 0.045, fill="ink", color=None)
    lines(c, at(0.46, 0.42), "first test", pos="right", align="left", gap=0, color="series1")
    lines(c, at(0.46, 0.28), "second test", pos="right", align="left", gap=0)
    say(c, at(0.5, 0)[0], -0.08, "good share before")
