"""A1, Chapter 10, fig:a1-10-growth-steps (section 3). The mean width of the shell of male blue swimming crabs at each stage: Josileen and Menon 2005,
their table for males. The days are sums of the mean times between two moults."""

import numpy as np

from _a1_10 import lead, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.3
STEP = [0, 2.83, 3.40, 4.33, 5.60, 5.63, 6.00, 7.88, 8.38, 14.83, 16.33, 15.80, 25.83, 30.33, 50.67, 73.71]
WIDE = [2.38, 4.23, 5.13, 6.55, 9.10, 12.13, 16.63, 23.17, 33.86, 46.38, 60.80, 82.25, 99.01, 122.13, 141.39, 159.86]


@figure("a1-10-growth-steps", size=(W, H), aspect="equal",
        alt="A plot. Across: days from the first crab stage, from 0 to 300. Up: width of the shell in millimetres, from 0 to 160. The line is a staircase with fifteen steps. The first steps are "
            "low and close together. The later ones are high and far apart: the last two flat parts are about 50 and 70 days long. The last step ends at 160 millimetres.")
def growth(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 300), (0, 160), box=(0.62, 0.55, W - 0.12, H - 0.36))
    for v in range(0, 161, 40):
        c.segment(f(0, v), f(300, v), color="light", width=0.6)
        c.text(tuple(f(0, v) - (0.07, 0)), str(v), pos="left", gap=0)
    for v in range(0, 301, 50):
        c.segment(f(v, 0), f(v, 0) - (0, 0.05), color="ink", width=0.8)
        c.text(tuple(f(v, 0) - (0, 0.17)), str(v), pos="center")
    c.path([f(0, 160), f(0, 0), f(300, 0)], color="ink", width=1.0)
    days = np.cumsum(STEP)
    pts = [f(0, WIDE[0])]
    for k in range(1, len(days)):
        pts += [f(days[k], WIDE[k - 1]), f(days[k], WIDE[k])]
    pts.append(f(296, WIDE[-1]))
    c.path([tuple(p) for p in pts], color="accent", width=2.2)
    for x, y in zip(days, WIDE, strict=True):
        c.circle(tuple(f(x, y)), 0.032, fill="accent", color=None)
    say(c, 0.10, H - 0.13, "width of the shell (mm)", pos="right", gap=0)
    say(c, (0.62 + W - 0.12) / 2, 0.12, "days since the first crab stage")
    p = f(days[13], (WIDE[12] + WIDE[13]) / 2)
    say(c, p[0] - 1.05, p[1] + 0.34, "a moult", pos="left", gap=0)
    lead(c, (p[0] - 1.02, p[1] + 0.32), (p[0] - 0.04, p[1]))
    q = f((days[14] + days[15]) / 2, WIDE[14])
    say(c, q[0], q[1] - 0.62, "between two moults")
    lead(c, (q[0], q[1] - 0.53), (q[0], q[1] - 0.04))
