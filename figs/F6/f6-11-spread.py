"""F6, Chapter 11, fig:f6-11-spread (03-does-the-dice-program-work.md). The exact chances for 8,000 peas."""

from math import exp, lgamma, log

import numpy as np

from _f6_11 import rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
PEAS, X0, X1 = 8000, 1700, 2900
LEFT, RIGHT, LOW, TOP = 0.25, W - 0.20, 0.55, 2.10


def at(count):
    return LEFT + (count - X0) / (X1 - X0) * (RIGHT - LEFT)


def chance(k, p):
    return exp(lgamma(PEAS + 1) - lgamma(k + 1) - lgamma(PEAS - k + 1) + k * log(p) + (PEAS - k) * log(1 - p))


def hill(p, high):
    ks = np.arange(X0, X1 + 1, 4)
    return [(at(k), LOW + (TOP - LOW) * chance(int(k), p) / high) for k in ks if chance(int(k), p) > high * 1e-3]


@figure("f6-11-spread", size=(W, H), aspect="equal",
        alt="A horizontal axis with the number of wrinkled peas among 8,000, from 1,700 to 2,900. A narrow hill around 2,000 is marked chance 1 in 4. A second narrow hill around 2,667 is marked chance 1 in 3. A pale band from 1,845 to 2,155 is marked the "
            "test passes, and the first hill lies inside it. The second hill lies far outside.")
def spread(c):
    c.view(0, W, 0, H)
    high = chance(2000, 0.25)
    c.polygon(rect(at(1845), LOW, at(2155), TOP + 0.10), fill=tint("ink", 0.90), color=None)
    for v in (1845, 2155):
        c.segment((at(v), LOW), (at(v), TOP + 0.10), color="muted", width=1.0, dash="dashed")
    say(c, at(2000), TOP + 0.24, "the test passes")
    right, wrong = hill(0.25, high), hill(1 / 3, high)
    c.polygon(right, fill=tint("wall", 0.45), color="ink", width=1.0)
    c.polygon(wrong, fill=tint("accent", 0.55), color="ink", width=1.0)
    say(c, at(2170), 1.55, "chance 1 in 4", pos="right")
    say(c, at(2667), 2.12, "chance 1 in 3", color="accent")
    c.segment((LEFT, LOW), (RIGHT, LOW), color="ink", width=1.0)
    for v in range(1800, 2801, 200):
        c.segment((at(v), LOW), (at(v), LOW - 0.05), color="ink", width=0.8)
        say(c, at(v), LOW - 0.17, f"{v:,}")
    say(c, (LEFT + RIGHT) / 2, 0.12, "wrinkled peas among 8,000")
