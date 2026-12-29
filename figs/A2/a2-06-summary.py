"""A2, Chapter 6, fig:a2-06-summary (summary.md). The times of the chapter on one line. Each step of the scale is ten times the one before."""

import math

from _a2_06 import SHADE, SKIN, fist, flame, hammer, oval, say, tube, w
from bhb.figlib import figure

W, H = w(1), 2.65
L, X1, Y = 1.42, 0.62, 0.92


def x(ms):
    return X1 + L * math.log10(ms)


MARKS = [(0.62, 0.85, "synapse", "0.7 to 1"), (1.72, 18, "knee reflex", "18"), (2.72, 95, "arm muscles", "below 100"), (3.46, 200, "ruler", "200"), (4.14, 378, "first pain", "378"), (4.88, 1148, "second pain", "1,148")]


@figure("a2-06-summary", size=(W, H), aspect="equal",
        alt="A line of time from 1 to 1,000 milliseconds on which each step is ten times the one before. Marks on it: one synapse 0.7 to 1, knee reflex 18, arm muscles after a shock to "
            "the finger below 100, catching a ruler 200, answer to the first pain 378, answer to the second pain 1,148. Above the marks are small pictures of a knee, a hand, a ruler "
            "and a flame. Below the line two brackets say cord and brain.")
def summary(c):
    c.view(0, W, 0, H)
    c.arrow((0.20, Y), (W - 0.02, Y), color="ink", width=1.2)
    for t, s in ((1, "1"), (10, "10"), (100, "100"), (1000, "1,000")):
        c.segment((x(t), Y - 0.05), (x(t), Y + 0.05), color="ink", width=1.0)
        say(c, x(t), Y - 0.17, s)
    say(c, 0.20, 0.10, "milliseconds", pos="right")
    c.segment((x(0.7), Y), (x(1), Y), color="accent", width=4.0)
    for q, t, a, b in MARKS:
        if t > 1:
            c.circle((x(t), Y), 0.05, fill="accent", color="ink", width=0.7)
        c.path([(x(t), Y + 0.08), (q, Y + 0.44)], color="ink", width=0.6)
        say(c, q, Y + 0.71, a)
        say(c, q, Y + 0.54, b, color="accent")
    # brackets
    for t0, t1, words in ((14, 105, "cord"), (180, 1250, "brain")):
        a, b = x(t0), x(t1)
        c.path([(a, 0.58), (a, 0.52), (b, 0.52), (b, 0.58)], color="ink", width=1.2)
        say(c, (a + b) / 2, 0.38, words)
    y = 2.18
    # synapse: two cells and a gap
    c.polygon(tube([(0.32, y + 0.30), (0.46, y + 0.18), (0.58, y + 0.07)], (0.07, 0.08, 0.22)), fill=SHADE, color="ink", width=0.9)
    c.polygon(oval(0.76, y - 0.14, 0.17, 0.13), fill="white", color="ink", width=0.9)
    # knee and hammer
    c.polygon(tube([(1.36, y + 0.12), (1.62, y + 0.13), (1.86, y + 0.11), (1.92, y - 0.04), (1.90, y - 0.26)], (0.22, 0.21, 0.18, 0.14, 0.11)), fill=SKIN, color="ink", width=1.0)
    hammer(c, 2.00, y + 0.0, 0.42, 12)
    # hand that pulls back
    fist(c, 2.70, y, 0.62)
    c.arrow((2.62, y), (2.42, y + 0.13), color="ink", width=1.4)
    # ruler
    c.polygon([(3.38, y - 0.30), (3.54, y - 0.30), (3.54, y + 0.34), (3.38, y + 0.34)], fill="white", color="ink", width=1.0)
    for k in range(9):
        c.segment((3.38, y - 0.24 + 0.065 * k), (3.47 if k % 2 == 0 else 3.43, y - 0.24 + 0.065 * k), color="ink", width=0.7)
    flame(c, 4.14, y - 0.22, 1.0)
    flame(c, 4.88, y - 0.22, 1.0, fill=SHADE)
