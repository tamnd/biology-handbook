"""F5, Chapter 3, fig:f5-03-rise-to-rest. The equation dx/dt = k - g x with k = 60 birds per hour and g = 0.5 per hour:
the marks of the slope and the curves, and what a double flow in or a double loss does."""

import math

from _f5_03 import CODE, Plot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two graphs of birds against hours. Panel a: short slope marks, rising below 120 and falling above it, and three"
       " solid curves from 0, 60 and 200 that all run to a dashed line at 120. Panel b: three curves from zero, solid to"
       " 120, dashed to 240 for double arrivals and dotted to 60 for double departures. An open ring marks half of each"
       " level: at 1.4 hours on the first two curves and at 0.7 hours on the third.")
K, G = 60.0, 0.5
BOX = (0.38, 2.36, 0.42, 1.98)


def x(t, k=K, g=G, x0=0.0):
    return k / g + (x0 - k / g) * math.exp(-g * t)


def plot(c):
    c.view(0, 2.52, 0, 2.4)
    p = Plot(c, BOX, (0, 8), (0, 270))
    p.frame((0, 2, 4, 6, 8), (0, 60, 120, 180, 240), "hours", "birds")
    return p


@figure("f5-03-rise-to-rest", size=(w(1), 2.85), panels=2, cols=2, alt=ALT)
def rise(a, b):
    p = plot(a)
    sx = (BOX[1] - BOX[0]) / 8
    sy = (BOX[3] - BOX[2]) / 270
    for i in range(12):
        for j in range(9):
            t, n = 0.35 + 0.68 * i, 15 + 30 * j
            dx, dy = sx, (K - G * n) * sy
            f = 0.055 / math.hypot(dx, dy)
            q = p.at(t, n)
            a.segment((q[0] - f * dx, q[1] - f * dy), (q[0] + f * dx, q[1] + f * dy), color="muted", width=0.5)
    p.level(K / G, color="ink")
    for x0 in (0, 60, 200):
        p.draw(lambda t, x0=x0: x(t, x0=x0), 0, 8, color="accent", width=1.4)
    a.caption = "from any start"
    p = plot(b)
    half = math.log(2) / G
    assert abs(half - 1.4) < 0.05 and abs(x(half) - 60) < 1e-9
    for k, g, dash, words, up in ((K, G, "solid", "as before", 14), (2 * K, G, "dashed", "double arrivals", 15),
                                  (K, 2 * G, "dotted", "double departures", 16)):
        p.draw(lambda t, k=k, g=g: x(t, k, g), 0, 8, color="accent" if dash == "solid" else "ink", dash=dash, width=1.4)
        h = math.log(2) / g
        b.point(p.at(h, k / g / 2), hollow=True, r=2.4)
        b.text(p.at(8.0, k / g + up), "\\strut " + words, pos="left", gap=0)
    b.caption = "two changes of the flows"
