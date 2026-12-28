"""E1, Chapter 7, fig:e1-07-advantage. The chance of fixation (1 - exp(-2Nsp))/(1 - exp(-2Ns)) for a start share of 0.2
and N = 20, 100 and 1000 copies (Kimura 1962)."""

import math

from _e1_07 import CODE, plot, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(0.9), 3.0)


def chance(n, s, p=0.2):
    if abs(s) < 1e-9:
        return p
    if n * s < -300:
        return 0.0
    return math.expm1(-2 * n * s * p) / math.expm1(-2 * n * s)


@figure("e1-07-advantage", size=SIZE, aspect="equal",
        alt="A graph of the chance of fixation from 0 to 1 against the advantage of the variant in one generation, from"
            " minus 5 to plus 5 percent. All curves pass through 0.2 at zero advantage. The curve for 20 copies rises"
            " slowly from 0.08 at minus 5 to 0.38 at plus 5. The curve for 100 copies rises faster, from near 0 to 0.86."
            " The curve for 1,000 copies is near 0 on the left side, jumps up close to zero and is near 1 on the right"
            " side.")
def advantage(c):
    wid, _ = sheet(c, *SIZE)
    f = plot(c, (-5, 5), (0, 1), (0.42, 0.42, wid - 0.15, 2.5), range(-5, 6), (0, 0.2, 0.4, 0.6, 0.8, 1),
             "advantage in one generation (percent)", "chance of fixation")
    c.segment(f(0, 0), f(0, 1), color="light", width=0.7)
    for n, color, width, dash in ((20, "ink", 1.2, "solid"), (100, "ink", 1.2, "dashed"), (1000, "accent", 1.6, "solid")):
        c.path(f.fn(lambda x, n=n: chance(n, x / 100), -5, 5, 401), color=color, width=width, dash=dash)
    c.point(f(0, 0.2), color="ink", r=2.6)
    words(c, *f(4.9, 0.26), "20 copies", pos="left")
    words(c, *f(2.35, 0.55), "100 copies", pos="right")
    words(c, *f(1.0, 0.9), "1,000 copies", pos="right")
