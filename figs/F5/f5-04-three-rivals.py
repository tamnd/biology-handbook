"""F5, Chapter 4, fig:f5-04-three-rivals (05-rivals-that-fit-as-well.md). Three curves fitted to the first seven readings
of Carlson's yeast, in hours 0 to 6 and carried on to hour 18. The constants come from our fit by least squares."""

import math

from _f5_04 import CODE, axes, line, logistic, marks, sheet, w, words, yeast  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.85)


def bell(t):
    return 7706 / 2 * (1 + math.erf(0.1196 * (t - 17.822)))


def gompertz(t):
    return 255000 * math.exp(math.log(9.889 / 255000) * math.exp(-0.0555 * t))


CURVES = ((lambda t: logistic(t, 0.5216, 657, 10.28), "accent", "solid", 1.3), (bell, "ink", "dashed", 1.0),
          (gompertz, "ink", "dotted", 1.3))


@figure("f5-04-three-rivals", size=SIZE,
        alt="Two graphs. Panel a, hours 0 to 6: three curves lie on top of each other through seven filled dots, from 9.6"
            " to 174.6. Panel b, hours 0 to 18, up to 1,000 units: the same seven dots and twelve hollow ones that level"
            " off near 660. The full curve, logistic, bends and levels off with the hollow dots at 653. The dashed curve,"
            " sum under a bell, and the dotted curve, Gompertz, go on up and leave the graph between hour 10 and hour"
            " 12.")
def rivals(c):
    sheet(c, *SIZE)
    hours, amounts = yeast()
    f = axes(c, (0, 6), (0, 200), (0.42, 0.5, 1.95, 2.25), marks(0, 2, 4, 6), marks(0, 50, 100, 150, 200), "hours",
             "yeast")
    g = axes(c, (0, 18), (0, 1000), (2.62, 0.5, 4.62, 2.25), marks(0, 6, 12, 18), marks(0, 200, 400, 600, 800) +
             [(1000, "1,000")], "hours", "yeast")
    for h, color, dash, width in CURVES:
        line(c, f, h, 0, 6, color=color, dash=dash, width=width)
        line(c, g, h, 0, 18, top=1000, n=700, color=color, dash=dash, width=width)
    for t, n in zip(hours, amounts):
        if t <= 6:
            c.point(f(t, n), r=1.8)
        c.point(g(t, n), r=1.6, hollow=t > 6)
    words(c, 0.0, 2.6, "(a)", pos="right")
    words(c, 2.2, 2.6, "(b)", pos="right")
    words(c, *g(10.0, 900), "Gompertz", pos="left")
    words(c, *g(12.4, 930), "sum under", pos="right")
    words(c, *g(12.4, 840), "a bell", pos="right")
    words(c, *g(11.3, 470), "logistic", pos="right", color="accent")
