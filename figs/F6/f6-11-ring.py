"""F6, Chapter 11, fig:f6-11-ring (01-a-machine-that-cannot-throw.md). The rule (5*number + 3) % 16 as a path."""

import numpy as np

from _f6_11 import code, head, say, w
from bhb.figlib import figure, tint

W, H = w(0.86), 3.40
CX, CY, R, DOT = 1.72, 1.70, 1.48, 0.15


def rule(number):
    return (5 * number + 3) % 16


def at(n):
    a = np.pi / 2 - 2 * np.pi * n / 16
    return np.array([CX + R * np.cos(a), CY + R * np.sin(a)])


@figure("f6-11-ring", size=(W, H), aspect="equal",
        alt="The numbers 0 to 15 stand in a circle, clockwise, with 0 at the top. An arrow leads from each number to the next one of the rule. The first four arrows are thick and red: from 7 to 6, to 1, to 8 and to 11. The other arrows are thin and "
            "grey, and together they form one closed path through all sixteen numbers. Beside the circle stands the rule: times 5, plus 3, the rest of the division by 16.")
def ring(c):
    c.view(0, W, 0, H)
    walk = [7]
    while rule(walk[-1]) != 7:
        walk.append(rule(walk[-1]))
    assert len(walk) == 16 and walk[:5] == [7, 6, 1, 8, 11]
    for i in list(range(4, 16)) + list(range(4)):
        a, b = at(walk[i]), at(rule(walk[i]))
        u = (b - a) / np.hypot(*(b - a))
        early = i < 4
        c.arrow(tuple(a + u * (DOT + 0.02)), tuple(b - u * (DOT + 0.03)), color="accent" if early else "muted", width=1.7 if early else 0.8)
    for n in range(16):
        c.circle(tuple(at(n)), DOT, n=40, fill=tint("accent", 0.70) if n == 7 else "white", color="ink", width=1.0)
        code(c, *at(n), str(n))
    x = 3.42
    head(c, x, 2.62, "the rule", pos="right")
    say(c, x, 2.38, "times 5", pos="right")
    say(c, x, 2.16, "plus 3", pos="right")
    say(c, x, 1.94, "rest of 16", pos="right")
    c.arrow((x + 0.08, 1.38), (x + 0.42, 1.38), color="accent", width=1.7)
    say(c, x, 1.18, "first four steps", pos="right")
    say(c, 2.52, 0.12, "start here", pos="right", color="accent")
