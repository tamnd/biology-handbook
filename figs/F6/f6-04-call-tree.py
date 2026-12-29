"""F6, Chapter 4, fig:f6-04-call-tree (06-functions-made-of-functions.md). Who calls whom, and what comes up."""

import math

from _f6_04 import code, flask, say, step, w
from bhb.figlib import figure

W, H = w(1), 3.45
DOUBLINGS = math.log2(2_100_000 / 520_000)
assert (f"{DOUBLINGS:.2f}", f"{180 / DOUBLINGS:.0f}") == ("2.01", "89")


@figure("f6-04-call-tree", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two trees of boxes. In panel a, growth: main at the top calls cellsPerMl twice, which gives 520000 and 2100000, and doublingMinutes, which calls doublings. The number 2.01 goes up from doublings to doublingMinutes, and 89 min "
            "goes up to main. In panel b, no growth: doublings sends up the words no growth, doublingMinutes puts doubling time in front, and main prints no answer with both.")
def tree(a, b):
    for c in (a, b):
        c.view(0, 2.56, 0, 2.95)
    flask(a, 0.30, 2.30, 0.62)
    step(a, 1.30, 2.62, 0.72, 0.34, "main")
    step(a, 0.62, 1.38, 1.02, 0.32, "cellsPerMl")
    step(a, 1.87, 1.38, 1.32, 0.32, "doublingMinutes")
    step(a, 1.87, 0.24, 1.02, 0.32, "doublings")
    a.arrow((0.98, 2.42), (0.62, 1.58), width=1.1)
    a.arrow((1.46, 2.42), (1.70, 1.58), width=1.1)
    a.arrow((1.74, 1.19), (1.74, 0.43), width=1.1)
    a.arrow((2.00, 0.43), (2.00, 1.19), color="accent", width=1.8)
    a.arrow((1.96, 1.57), (1.62, 2.43), color="accent", width=1.8)
    code(a, 2.07, 0.81, "2.01", pos="right", color="accent")
    say(a, 1.92, 2.05, "89 min", pos="right", color="accent")
    code(a, 0.62, 1.06, "520000")
    code(a, 0.62, 0.84, "2100000")
    step(b, 0.86, 2.62, 0.72, 0.34, "main")
    step(b, 0.86, 1.38, 1.32, 0.32, "doublingMinutes")
    step(b, 0.86, 0.24, 1.02, 0.32, "doublings")
    for y0, y1 in ((0.43, 1.19), (1.57, 2.42)):
        b.arrow((0.72, y1), (0.72, y0), width=1.1)
        b.arrow((1.00, y0), (1.00, y1), color="accent", width=1.8)
    say(b, 1.10, 0.81, "no growth", pos="right", color="accent")
    for i, words in enumerate(("doubling time:", "no growth")):
        say(b, 1.10, 2.08 - 0.19 * i, words, pos="right", color="accent")
    for i, words in enumerate(("no answer:", "doubling time:", "no growth")):
        say(b, 1.30, 2.81 - 0.19 * i, words, pos="right")
    a.caption, b.caption = "growth", "no growth"
