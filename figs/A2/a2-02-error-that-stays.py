"""A2, Chapter 2, fig:a2-02-error-that-stays. The model dx/dt = L - (k + g) x with a load of 4 degrees in an hour and a leak of 0.2 per hour:
the course of the distance for three answers, and the distance at rest for all answers from 0 to 20 per hour."""

import math

from _a2_02 import CODE, Plot, say, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two graphs. Left: distance from the set point in degrees against minutes from 0 to 120. A load begins at 0. Three curves rise and level off, at 2.0 for a weak answer, at 0.5 for a middle one and at 0.25 for a"
       " strong one. None comes back to the line at zero. Right: distance at rest against the strength of the answer g from 0 to 20 per hour. The curve falls steeply at first and then flattens, and stays above zero.")
L, K = 4.0, 0.2
REST = {1.8: 2.0, 7.8: 0.5, 15.8: 0.25}
BOX = (0.36, 2.42, 0.48, 2.25)


@figure("a2-02-error-that-stays", size=(w(1), 3.0), panels=2, cols=2, alt=ALT)
def rest(a, b):
    for g, x in REST.items():
        assert abs(L / (K + g) - x) < 1e-9
    a.view(0, 2.62, 0, 2.67)
    p = Plot(a, BOX, (0, 120), (0, 2.2))
    p.frame((0, 30, 60, 90, 120), (0, 1, 2), "minutes", "°C above the set point")
    for (g, x), (t, dy, words) in zip(REST.items(), ((118, -0.26, "weak answer"), (118, 0.12, "middle answer"), (118, -0.105, "strong answer"))):
        p.draw(lambda m, x=x, g=g: x * (1 - math.exp(-(K + g) * m / 60)), 0, 120)
        q = p.at(t, x)
        say(a, q[0], q[1] + (dy), words, pos="left", gap=0)
    a.caption = "after a load begins"
    b.view(0, 2.62, 0, 2.67)
    p = Plot(b, BOX, (0, 20), (0, 5))
    p.frame((0, 5, 10, 15, 20), (0, 1, 2, 3, 4, 5), "answer $g$ for each hour", "°C at rest")
    p.draw(lambda g: L / (K + g), 0.6, 20)
    for (g, x), words in zip(REST.items(), ("2.0", "0.5", "0.25")):
        q = p.at(g, x)
        b.point(q, r=2.4)
        say(b, q[0] + (0.08 if g < 2 else 0), q[1] + (0.06 if g < 2 else 0.15), words, pos="right" if g < 2 else "center", gap=0)
    b.caption = "for each strength"
