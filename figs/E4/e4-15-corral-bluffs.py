"""E4, Chapter 15, fig:e4-15-corral-bluffs (01-mammals-in-the-empty-world.md). The largest mammals of Corral Bluffs by the time after the
asteroid; the ranges of mass are those on the page of the Denver Museum (dmnscorralbluffs). The three outlines are restored and have
their true sizes beside each other: a rat, a raccoon and a wolf."""

import math

from _e4_15 import beast, line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.4
X0, Y0 = 0.72, 0.56


def xt(t):
    return X0 + 0.18 + t * 0.00525


def ym(m):
    return Y0 + 0.88 * (math.log10(m) + 1)


@figure("e4-15-corral-bluffs", size=(W, H), aspect="equal",
        alt="A chart with thousand years after the asteroid from 0 to 800, and body mass on a scale from 0.1 to 100 kilograms that multiplies by ten at each step. Bars show the largest mammals:"
            " about 0.5 kilograms at the start, about 6 at 100, 4 to 6 and 30 to 47 at 300, 47 to 77 at 680 and 34 to 56 at 720 thousand years. Three outlines, as large as a rat, a raccoon and a"
            " wolf, stand by the bars.")
def corral(c):
    c.view(0, W, 0, H)
    for m, word in ((0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
        line(c, (X0, ym(m)), (5.15, ym(m)), color="light", width=0.6)
        say(c, X0 - 0.06, ym(m), word, pos="left")
    for m in (0.2, 0.5, 2, 5, 20, 50):
        line(c, (X0, ym(m)), (X0 + 0.04, ym(m)), width=0.5)
    line(c, (X0, Y0), (5.2, Y0), width=0.7)
    line(c, (X0, Y0), (X0, ym(100) + 0.06), width=0.7)
    for t in range(0, 801, 100):
        line(c, (xt(t), Y0), (xt(t), Y0 - 0.05), width=0.7)
        if t % 200 == 0:
            say(c, xt(t), Y0 - 0.15, str(t))
    say(c, (X0 + 5.2) / 2, 0.15, "thousand years after the asteroid")
    say(c, 0.03, ym(100) + 0.17, "body mass (kg)", pos="right")
    beast(c, xt(0) + 0.42, ym(0.5) - 0.10, 0.25, width=0.6)
    beast(c, xt(100) + 0.50, ym(6) - 0.62, 0.60, width=0.7)
    beast(c, xt(300) + 0.98, ym(40) - 0.92, 0.98, heavy=0.12)
    for t, low, high in ((0, 0.46, 0.54), (100, 5.4, 6.6), (300, 4, 6), (300, 30, 47), (680, 47, 77), (720, 34, 56)):
        c.polygon([(xt(t) - 0.055, ym(low)), (xt(t) + 0.055, ym(low)), (xt(t) + 0.055, ym(high)), (xt(t) - 0.055, ym(high))], fill="accent", color="ink", width=0.5)
