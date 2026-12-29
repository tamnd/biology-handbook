"""G2, Chapter 2, fig:g2-02-rooms. All sequences of two bases, and the count of sequences against the length."""

import math

from _g2_02 import fill, frame, inch, say, w
from bhb.figlib import figure

W, H = w(1), 2.90


@figure("g2-02-rooms", size=(W, H), aspect="equal",
        alt=("Panel a: a square of four rows and four columns with the sixteen sequences of two bases, from AA to TT. Panel b: the number of "
        "sequences, on a scale with equal steps for equal factors, against the length from 0 to 20 bases. The dots lie on a straight "
        "line from 1 to about a million million. A dashed line marks the length of the human genome, three thousand million pairs. The "
        "dot at 16 is the first one above it."))
def rooms(c):
    inch(c, W, H)
    s, x0, y0 = 0.44, 0.10, 0.52
    for i, a in enumerate("ACGT"):
        for j, b in enumerate("ACGT"):
            x, y = x0 + j * (s + 0.06), y0 + (3 - i) * (s + 0.06)
            for k, one in enumerate((a, b)):
                c.path([(x + k * s / 2, y), (x + (k + 1) * s / 2, y), (x + (k + 1) * s / 2, y + s), (x + k * s / 2, y + s)], closed=True, fill=fill(one, 0.6), color=fill(one, 0.6), width=0.2)
                c.text((x + (k + 0.5) * s / 2, y + s / 2), r"\strut " + one, pos="center")
    at = frame(c, 2.92, y0, 2.18, 1.86, (0, 20), (1, 1e13), (0, 4, 8, 12, 16, 20), (1, 1e3, 1e6, 1e9, 1e12), "length (bases)", "number of sequences", fy=math.log10,
               ynames=("$1$", "$10^3$", "$10^6$", "$10^9$", "$10^{12}$"))
    genome = 3.055e9
    assert 4 ** 15 < genome < 4 ** 16
    c.path([at(0, genome), at(20, genome)], color="muted", width=1.0, dash="dashed")
    say(c, at(0.4, genome)[0], at(0, genome)[1] + 0.13, "human genome", "right")
    for n in range(21):
        c.circle(at(n, 4 ** n), 0.036 if n != 16 else 0.055, fill="ink" if n != 16 else "series5", color="white", width=0.3)
    say(c, 0.0, H - 0.10, "(a)", "right")
    say(c, 2.52, H - 0.10, "(b)", "right")
