"""F2, Chapter 5, fig:charge-screening. Two opposite charges in empty space (left) pull strongly; the same two in
water (right), each wrapped in a shell of water molecules, pull about one eightieth as hard."""

import math

from _f2_05 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint


def ion(c, at, sign):
    col = "signal" if sign == "+" else "water"
    c.circle(at, 0.34, fill=tint(col, 0.4), color=col, width=1.0)
    c.text(at, sign, pos="center")


def shell(c, at, n=8, rad=0.72):
    for k in range(n):
        a = 2 * math.pi * k / n
        p = (at[0] + rad * math.cos(a), at[1] + rad * math.sin(a))
        c.circle(p, 0.1, fill=tint(WATER, 0.45), color=WATER, width=0.4)


@figure("f2-05-charge-screening", size=(w(0.9), 2.6), aspect="auto",
        alt="On the left, a positive ion and a negative ion in empty space, joined by a thick arrow marked strong"
            " pull. On the right, the same two ions in water: each ion is surrounded by a shell of small water"
            " molecules, and the arrow between the two ions is now thin, marked weak pull, about one eightieth.")
def charge_screening(c):
    # left: in empty space, strong pull
    a1, a2 = (0.6, 1.2), (2.6, 1.2)
    ion(c, a1, "+")
    ion(c, a2, "\u2212")
    c.arrow((a1[0] + 0.4, 1.2), (a2[0] - 0.4, 1.2), color="accent", width=2.6)
    c.arrow((a2[0] - 0.4, 1.2), (a1[0] + 0.4, 1.2), color="accent", width=2.6)
    c.text((1.6, 1.7), "strong pull", pos="above", size="footnotesize", color="accent")
    c.text((1.6, -0.3), "in empty space", pos="below", size="footnotesize", color="mutedtext")

    # right: in water, weak pull
    b1, b2 = (5.8, 1.2), (8.6, 1.2)
    shell(c, b1)
    shell(c, b2)
    ion(c, b1, "+")
    ion(c, b2, "\u2212")
    c.arrow((b1[0] + 0.9, 1.2), (b2[0] - 0.9, 1.2), color="accent", width=0.8)
    c.arrow((b2[0] - 0.9, 1.2), (b1[0] + 0.9, 1.2), color="accent", width=0.8)
    c.text((7.2, 2.0), "weak pull, about 1/80", pos="above", size="footnotesize", color="accent")
    c.text((7.2, -0.3), "in water", pos="below", size="footnotesize", color="mutedtext")
