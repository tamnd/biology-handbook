"""B1, Chapter 13, fig:b1-13-two-counts (section 1). Human cells and bacteria of one man, by number and by mass."""

import math

from _b1_13 import GREY, PALE, head, lead, say, w
from bhb.figlib import figure

W, H = w(1), 3.0
D = 0.143
HUMAN, RED, BACTERIA = 100, 84, 127
BIG = 0.66
SMALL = BIG * (0.2 / 70) ** (1 / 3)


@figure("b1-13-two-counts", size=(W, H), aspect="equal",
        alt="Two fields of dots and two balls. The upper field has 100 dots for human cells: 84 are filled as red blood cells and 16 are open as all other cells. "
            "The lower field has 127 dots for bacteria. At the right a large ball stands for the 70 kilograms of the man, and a tiny ball for the 0.2 kilograms of "
            "his bacteria.")
def counts(c):
    c.view(0, W, 0, H)
    head(c, 1.48, H - 0.12, "By number")
    head(c, 4.42, H - 0.12, "By mass")
    say(c, 0.02, 2.56, "30 trillion human cells", pos="right")
    for k in range(HUMAN):
        p = (0.12 + D * (k % 20), 2.33 - D * (k // 20))
        c.circle(p, 0.048, fill=GREY if k < RED else "white", color="ink", width=0.5)
    say(c, 0.02, 1.42, "38 trillion bacteria", pos="right")
    for k in range(BACTERIA):
        c.circle((0.12 + D * (k % 20), 1.19 - D * (k // 20)), 0.048, fill="accent", color=None)
    c.circle((3.18, 2.33), 0.048, fill=GREY, color="ink", width=0.5)
    say(c, 3.27, 2.33, "red", pos="right")
    c.circle((3.18, 2.10), 0.048, fill="white", color="ink", width=0.5)
    say(c, 3.27, 2.10, "other", pos="right")
    c.circle((4.42, 1.78), BIG, fill=PALE, color="ink", width=0.9)
    say(c, 4.42, 1.78, r"70 kg")
    c.circle((4.42, 0.62), SMALL, fill="accent", color=None)
    say(c, 4.42, 0.32, "bacteria, 0.2 kg")
    assert math.isclose((BIG / SMALL) ** 3, 350)
