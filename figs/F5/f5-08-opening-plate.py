"""F5, Chapter 8, fig:f5-08-opening-plate (index.md). A tube with three proteins, and the share of KaiC with phosphate
over three days. The wave is a drawing with a period of 24 hours, not a measurement."""

import math

from _f5_08 import CODE, axes, sheet, six, tube, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.75)


@figure("f5-08-opening-plate", size=SIZE,
        alt="On the left a small plastic tube with a pointed end, a closed lid and clear liquid in its lower half. Rings"
            " of six stand for KaiC in it. On the right a smooth wave rises and falls three times in 72 hours, with one"
            " top in each day.")
def plate(c):
    sheet(c, *SIZE)
    tube(c, 0.78, 0.42, 2.0, level=0.52)
    for x, y, dots in ((0.67, 1.25, 4), (0.9, 1.08, 3), (0.72, 0.93, 5)):
        six(c, x, y, 0.062, width=0.5, dots=0)
    words(c, 0.78, 0.18, "three proteins, ATP, water")
    f = axes(c, (0, 72), (0, 1.1), (2.3, 0.62, 4.9, 2.1), [(t, str(t)) for t in (0, 24, 48, 72)], [], "hours in the tube",
             "share of KaiC with phosphate")
    for t in (24, 48, 72):
        c.segment(f(t, 0), f(t, 1.05), color="light", width=0.6)
    c.path([f(0.5 * k, 0.55 - 0.4 * math.cos(2 * math.pi * (0.5 * k - 3) / 24)) for k in range(145)], color="accent",
           width=1.5)
    c.segment((1.28, 1.2), (1.95, 1.2), color="muted", width=0.9, arrow="->")
