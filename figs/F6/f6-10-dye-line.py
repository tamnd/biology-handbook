"""F6, Chapter 10, fig:f6-10-dye-line (07-a-photograph-is-a-grid-of-numbers.md). Six cups of dye and one line."""

from _f6_10 import ABSORB, SPOONS, code, cup, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
SLOPE, START = 0.0605, 0.0008


@figure("f6-10-dye-line", size=(W, H), aspect="equal",
        alt="Above, a row of six cups seen from above on white paper, the first with clear water and the next four in "
            "stronger and stronger blue, for 0, 2, 4, 6 and 8 spoons of stock; the sixth has a question mark and a middle "
            "blue. A small square is marked in each cup. Below, a graph with the spoons of stock in 10 spoons on the "
            "horizontal axis from 0 to 8 and the absorbance from 0 to 0.5 upwards. Five points lie close to a straight "
            "line through zero. A dashed line goes from 0.299 on the vertical axis to the line and down to 4.92 spoons.")
def dye_line(c):
    c.view(0, W, 0, H)
    for i, n in enumerate([0, 2, 4, 6, 8, 4.92]):
        x = 0.62 + 0.80 * i
        cup(c, x, 3.10, 0.32, n)
        if i < 5:
            code(c, x, 2.62, str(n))
        else:
            head(c, x, 2.62, "?")
    a, b, y0, y1 = 1.00, 4.62, 0.50, 2.14

    def at(x, y):
        return a + x / 8 * (b - a), y0 + y / 0.5 * (y1 - y0)
    c.arrow((a, y0), (b + 0.28, y0), width=1.0)
    c.arrow((a, y0), (a, y1 + 0.16), width=1.0)
    for x in SPOONS:
        c.segment(at(x, 0), (at(x, 0)[0], y0 - 0.05), color="ink", width=0.9)
        code(c, at(x, 0)[0], y0 - 0.15, str(x))
    for i in range(6):
        p = at(0, i / 10)
        c.segment(p, (p[0] - 0.05, p[1]), color="ink", width=0.9)
        say(c, p[0] - 0.08, p[1], f"{i / 10:.1f}" if i else "0", pos="left")
    say(c, (a + b) / 2, 0.12, "spoons of stock in 10 spoons")
    say(c, a + 0.10, y1 + 0.16, "absorbance", pos="right")
    say(c, b + 0.60, y0 + 0.22, "simulated data", pos="left", color="mutedtext")
    c.segment(at(0, START), at(8.4, START + 8.4 * SLOPE), color="series1", width=1.6)
    p = at((0.299 - START) / SLOPE, 0.299)
    c.path([(a, p[1]), p, (p[0], y0)], color="ink", width=1.1, dash="dashed")
    for x, y in zip(SPOONS, ABSORB):
        c.circle(at(x, y), 0.055, n=30, fill="series1", color="ink", width=0.6)
    say(c, a + 0.08, p[1] + 0.12, "0.299", pos="right")
    say(c, p[0] + 0.06, y0 + 0.42, "4.92", pos="right")
