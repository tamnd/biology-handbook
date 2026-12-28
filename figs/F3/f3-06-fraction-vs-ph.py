"""F3, Chapter 6, fig:f3-06-fraction-vs-ph. The charged fraction of an acid group with a pKa of 4, against the pH."""

import numpy as np
from _f3_06 import PKA
from _f3_kit import CODE, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-06-fraction-vs-ph",
    size=(4.49, 2.7),
    alt="A graph with pH on the horizontal axis from 0 to 14 and the fraction of a carboxyl group that has"
    " lost its proton, and so carries a negative charge, on the vertical axis from 0 to 1. The curve is a"
    " smooth S-shape that passes through one half at the pKa of 4, where half the groups are charged. A"
    " dashed vertical line at pH 7 meets the curve near the top, where the fraction charged is about"
    " 0.999. A note reads at a pH two or more units above the pKa the group is more than 99 percent"
    " charged.")
def fraction_vs_ph(c):
    inch(c)
    wx, wy = 0.27, 1.7
    c.arrow((0, 0), (14.4 * wx, 0), width=0.9)
    c.arrow((0, 0), (0, 1.12 * wy), width=0.9)
    xs = np.linspace(0, 14, 90)
    c.curve([(v * wx, wy / (1 + 10 ** (4 - v))) for v in xs], color="dna", width=1.6)
    for v in range(0, 15, 2):
        c.segment((v * wx, 0), (v * wx, -0.05), width=0.9)
        c.text((v * wx, -0.07), str(v), pos="below")
    for v, words in ((0, "0"), (0.5, "0.5"), (1, "1")):
        c.segment((0, v * wy), (-0.05, v * wy), width=0.9)
        c.text((-0.07, v * wy), words, pos="left")
    c.text((7 * wx, -0.26), "pH", pos="below")
    c.text((-0.3, 1.14 * wy), "fraction charged", pos=60)
    c.segment((7 * wx, 0), (7 * wx, 1.0 * wy), color="muted", width=1.0, dash="dashed")
    c.point((4 * wx, wy / 2), color="accent", r=2.8)
    c.point((7 * wx, 0.999 * wy), color="accent", r=2.8)
    lines(
        c, (3.65 * wx, wy / 2 + 0.03), f"half charged|at the {PKA}, 4", pos="left", align="right", gap=0, color="accent"
    )
    c.text((7 * wx, wy + 0.06), "0.999 at pH 7", pos="above", color="accent")
    lines(
        c,
        (7.6 * wx, 0.45 * wy),
        f"two units above the {PKA}:|over 99 percent charged",
        pos="right",
        align="left",
        gap=0,
    )
