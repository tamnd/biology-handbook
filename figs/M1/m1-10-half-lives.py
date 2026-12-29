"""M1, Chapter 10, fig:m1-10-half-lives (section 2). Half-lives of six reactions in water at 25 degrees with no enzyme, on a scale of powers of ten."""

import math

from _m1_10 import Plot, say, w
from bhb.figlib import figure

W, H = w(1), 3.35
YEAR = 3.156e7
# half-lives in seconds: Stockbridge and others 2010, Miller and Wolfenden 2002
ROWS = [("bicarbonate", 27, "27 s"), ("ATP and glucose", 6 * YEAR, "6 years"), ("peptide bond", 600 * YEAR, "600 years"),
        ("fumarate", 7e5 * YEAR, "700,000 years"), ("OMP", 78e6 * YEAR, "78 million years"), ("phosphate ester", 1.1e12 * YEAR, r"$1.1 \times 10^{12}$ years")]
EARTH = 4.5e9 * YEAR


@figure("m1-10-half-lives", size=(W, H), aspect="equal",
        alt="A chart with the half-life in seconds along the bottom, from a thousandth of a second to ten to the power 21, each large step a thousand times "
            "longer. Six rows, each with a dot for the half-life with no enzyme: bicarbonate 27 seconds, ATP and glucose 6 years, a peptide bond 600 years, "
            "fumarate 700,000 years, OMP 78 million years, a phosphate ester 1.1 million million years. In the row of OMP a second dot, in plum, stands at 18 "
            "thousandths of a second, with a long arrow to it. A dashed line marks the age of the Earth.")
def half_lives(c):
    c.view(0, W, 0, H)
    f = Plot(c, (1.30, 0.52, W - 0.14, 2.92), (-3, 21), (0, 6))
    a, b, d, e = f.box
    c.path([(a, b), (d, b)], width=0.8)
    for k in range(-3, 22, 3):
        x = f(k, 0)[0]
        c.path([(x, b), (x, b - 0.05)], width=0.8)
        c.path([(x, b), (x, e)], color="light", width=0.4)
        say(c, x, b - 0.17, rf"$10^{{{k}}}$" if k else "$1$")
    say(c, (a + d) / 2, 0.12, "half-life in seconds")
    x = f(math.log10(EARTH), 0)[0]
    gap = f(0, 0.5)[1] + 0.15         # the words of the last row stand in a gap of the line
    c.path([(x, gap + 0.10), (x, e + 0.10)], color="ink", width=0.9, dash="dashed")
    c.path([(x, b), (x, gap - 0.10)], color="ink", width=0.9, dash="dashed")
    say(c, x, e + 0.24, "age of the Earth")
    for k, (name, t, words) in enumerate(ROWS):
        x, y = f(math.log10(t), 5.5 - k)
        say(c, a - 0.10, y, name, pos="left", gap=0)
        c.path([(a, y), (d, y)], color="muted", width=0.5)
        if name == "OMP":
            q = f(math.log10(0.018), 5.5 - k)
            c.arrow((x - 0.08, y), (q[0] + 0.07, y), color="protein", width=1.8)
            c.circle(q, 0.055, fill="protein", color="protein")
            say(c, q[0] - 0.05, y + 0.15, "with enzyme: 18 ms", pos="right", color="protein", gap=0)
        c.circle((x, y), 0.055, fill="ink", color="ink")
        say(c, x + 0.05, y + 0.15, words, pos="left" if t > 1e10 else "right", gap=0)
