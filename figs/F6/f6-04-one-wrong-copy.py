"""F6, Chapter 4, fig:f6-04-one-wrong-copy (01-say-it-once-in-a-function.md). Three copies of a rule, and one function."""

import math

from _f6_04 import HOT, STEP, ball, code, egg, step, w, yeast
from bhb.figlib import figure

W, H = w(1), 3.05
Y = [2.18, 1.32, 0.42]
B, D, E = 1.0, 5.0, 120.0
WRONG = math.pi / 6 * D * D * B
assert [f"{math.pi / 6 * B ** 3:.2f}", f"{WRONG:.1f}", f"{math.pi / 6 * D ** 3:.1f}", f"{math.pi / 6 * E ** 3:.0f}"] == ["0.52", "13.1", "65.4", "904779"]


def cells(c):
    ball(c, 0.28, Y[0], 0.07)
    yeast(c, 0.28, Y[1], 0.15)
    egg(c, 0.28, Y[2], 0.21)


@figure("f6-04-one-wrong-copy", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two panels. Panel a, three copies: a bacterium, a yeast cell and an egg cell each have their own box with a rule, d times d times d. In the box of the yeast cell one d is a b, the width of the bacterium, and the box is marked. "
            "The results are 0.52, 13.1 and 904779. Panel b, one function: the same three cells lead to one box with the name ballVolume, and the results are 0.52, 65.4 and 904779. The cells are not drawn to scale.")
def copies(a, b):
    for c in (a, b):
        c.view(0, 2.56, 0, 2.55)
        cells(c)
    for y, rule, out in zip(Y, ("d * d * d", "d * d * b", "d * d * d"), ("0.52", "13.1", "904779")):
        bad = rule[-1] == "b"
        a.arrow((0.58, y), (0.72, y), width=1.1)
        step(a, 1.17, y, 0.82, 0.34, rule, fill=HOT if bad else STEP, color="accent" if bad else "ink", k=1.5 if bad else 1.0)
        a.arrow((1.63, y), (1.81, y), width=1.1)
        code(a, 1.86, y, out, pos="right", color="accent" if bad else "ink")
    step(b, 1.22, Y[1], 0.88, 0.50, "ballVolume")
    for y, dy, out in zip(Y, (0.29, 0.0, -0.29), ("0.52", "65.4", "904779")):
        if dy:
            b.arrow((0.58, y), (0.94, Y[1] + dy), width=1.1)
            b.arrow((1.50, Y[1] + dy), (1.81, y), width=1.1)
        else:
            b.arrow((0.54, y), (0.74, y), width=1.1)
            b.arrow((1.69, y), (1.85, y), width=1.1)
        code(b, 1.90, y, out, pos="right")
    a.caption, b.caption = "three copies", "one function"
