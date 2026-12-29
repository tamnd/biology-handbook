"""P1, Chapter 4, fig:p1-04-sunflower (section 7). The rule of Vogel with the golden angle and with 135 degrees; every place is computed."""

import numpy as np

from _p1_04 import GREY, florets, lead, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
N, M = 700, 300


@figure("p1-04-sunflower", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a: a disc of 700 dots placed by the rule with the golden angle. They fill the disc evenly. One row of dots that are 34 numbers apart is marked in one colour and "
            "curves one way, and one row of dots that are 55 numbers apart is marked in another colour and curves the other way. Panel b: a smaller disc of 300 dots "
            "placed with a turn of 135 degrees, three eighths of a circle. The dots stand in eight straight rays with empty wedges between them.")
def heads(a, b):
    c = 1.18 / np.sqrt(N)
    a.view(-1.30, 1.30, -1.24, 1.36)
    p = florets(N, 137.508, c)
    a.stipple(p, 0.030, color=GREY)
    for step, start, col in ((34, 12, "series1"), (55, 26, "series2")):
        ix = np.arange(start, N + 1, step) - 1
        a.path(p[ix], color=col, width=0.9)
        for q in p[ix]:
            a.circle(q, 0.030, fill=col, color=None, n=24)
    say(a, -1.02, 1.22, "34 apart")
    lead(a, (-0.72, 1.20), (-0.55, 1.10))
    say(a, 1.00, 1.08, "55 apart")
    lead(a, (1.12, 0.98), (1.16, 0.27))
    a.caption = "turn of 137.508 degrees"
    b.view(-1.30, 1.30, -1.24, 1.36)
    b.stipple(florets(M, 135.0, c), 0.030, color=GREY)
    b.caption = "turn of 135 degrees"
