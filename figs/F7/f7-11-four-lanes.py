"""F7, Chapter 11, fig:f7-11-four-lanes. Chains that stop, and the gel that sorts them, both worked out from the start of the yeast gene PGK1.

A chain of n letters stands behind a primer of 20 letters. Its way in the gel falls with the logarithm of its whole length."""

import math

from _f7_11 import BACK, CODE, PAIR, PGK1, card, head, inch, letter, lines, say, tint  # noqa: F401
from bhb.figlib import figure

N = 18


@figure(
    "f7-11-four-lanes",
    size=(5.29, 3.6),
    alt=(
        "Panel (a), the tube with stop letters for T. A blue template with the letters T A C A G A A A T. Below it four orange new "
        "strands of growing length. Each begins with the same primer and ends with a T in a frame. Panel (b), a gel with four lanes "
        "A, C, G and T and eighteen bands, one at each height. Read from the bottom, the lanes give A T G T C T T T A T C T T C A A A G."
    ))
def four_lanes(c):
    inch(c)
    head(c, -0.05, 3.42, "(a)~Tube T", pos="right", gap=0)
    step, x0, y = 0.215, 0.5, 2.7
    say(c, -0.05, y + 0.3, "template", pos="right", gap=0, color="series1")
    c.segment((-0.02, y), (x0 + 9 * step, y), color="series1", width=4.5)
    for i in range(9):
        x = x0 + step * (i + 0.5)
        letter(c, x, y - 0.17, PAIR[PGK1[i]])
    for k, n in enumerate([i + 1 for i in range(9) if PGK1[i] == "T"][:4]):
        v = 2.05 - 0.5 * k
        end = x0 + step * n
        c.segment((-0.02, v), (end, v), color="series2", width=4.5)
        c.segment((-0.02, v), (x0 - 0.08, v), color="ink", width=4.5)
        for i in range(n):
            x = x0 + step * (i + 0.5)
            if i == n - 1:
                c.rounded_rect(x - 0.085, v + 0.07, x + 0.085, v + 0.29, 0.02, fill=tint("series2", 0.75), color="series2", width=1.1)
            letter(c, x, v + 0.18, PGK1[i])
    say(c, -0.05, 0.22, "primer", pos="right", gap=0)
    c.segment((0.55, 0.22), (0.75, 0.22), color="ink", width=4.5)
    say(c, 0.92, 0.22, "new strand", pos="right", gap=0, color="series2")
    # the gel
    gx, gw, top, low = 3.1, 0.36, 2.92, 0.3
    head(c, 2.72, 3.42, "(b)~The gel", pos="right", gap=0)
    c.rounded_rect(gx - 0.05, low - 0.16, gx + 4 * gw + 0.05, top + 0.12, 0.04, fill="#EEF0F2", color="ink", width=0.9, layer=BACK)
    for k, a in enumerate("ACGT"):
        letter(c, gx + gw * (k + 0.5), 3.18, a)
    a, b = math.log(21), math.log(20 + N)
    for i in range(N):
        v = low + (top - low) * (math.log(21 + i) - a) / (b - a)
        x = gx + gw * ("ACGT".index(PGK1[i]) + 0.5)
        c.rounded_rect(x - 0.13, v - 0.021, x + 0.13, v + 0.021, 0.015, fill="ink", color=None)
        letter(c, gx + 4 * gw + 0.2, v, PGK1[i])
    c.arrow((gx + 4 * gw + 0.42, low), (gx + 4 * gw + 0.42, top), color="series2", width=1.6)
    lines(c, (gx - 0.13, low + 0.1), "short", pos="left", gap=0, color="mutedtext")
    lines(c, (gx - 0.13, top - 0.02), "long", pos="left", gap=0, color="mutedtext")
