"""B1, Chapter 8, fig:b1-08-heat-lines (section 2). D against temperature for growing cells and for spores, from two published fits."""

import math

from _b1_08 import say, w
from bhb.figlib import figure

W, H = w(1), 3.4
X0, X1, Y0, Y1 = 0.95, 5.05, 0.52, 3.10


def X(T):
    return X0 + (X1 - X0) * (T - 48) / 94


def Y(lg):
    return Y0 + (Y1 - Y0) * (lg + 2) / 8


def k12(T):
    return math.log10(5.67) - (T - 56.3) / 4.11


def geo(T):
    return -0.0468 - (T - 125) / 8.66


@figure("b1-08-heat-lines", size=(W, H), aspect="equal",
        alt="A plot of the time that leaves one tenth, on a log scale from a hundredth of a minute to a year, against the temperature from 50 to 140 degrees Celsius. A steep line for growing cells falls from some hours at 50 degrees to a hundredth of a minute at 68. A line for spores lies far to the right and falls less steeply. Parts outside the measured range are dashed. Dotted lines mark milk at 72, boiling water at 100 and the steam oven at 121 degrees.")
def lines(c):
    c.view(0, W, 0, H)
    for k, lab in ((-2, "0.01 min"), (0, "1 min"), (math.log10(60), "1 hour"), (math.log10(1440), "1 day"), (math.log10(525960), "1 year")):
        c.segment((X0, Y(k)), (X1, Y(k)), color="light", width=0.6)
        say(c, X0 - 0.05, Y(k), lab, pos="left", size="footnotesize")
    for T in (60, 80, 100, 120, 140):
        c.segment((X(T), Y0), (X(T), Y0 - 0.05), color="ink", width=0.8)
        say(c, X(T), Y0 - 0.16, str(T), size="footnotesize")
    c.segment((X0, Y0), (X1 + 0.08, Y0), color="ink", width=0.9)
    c.segment((X0, Y0), (X0, Y1 + 0.02), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.12, r"temperature (\textdegree C)")
    say(c, 0.02, H - 0.10, "time that leaves one tenth", pos="right")
    for T, words in ((72, "milk"), (100, "boiling water"), (121, "steam oven")):
        c.path([(X(T), Y0), (X(T), Y(5.72) + 0.02)], color="muted", width=0.8, dash="dotted")
        say(c, X(T), Y(5.72) + 0.11, words, size="footnotesize")
    c.segment((X(49.5), Y(k12(49.5))), (X(60.6), Y(k12(60.6))), color="accent", width=2.2)
    c.path([(X(60.6), Y(k12(60.6))), (X(67.62), Y(-2))], color="accent", width=1.3, dash="dashed")
    c.segment((X(97.5), Y(geo(97.5))), (X(137.5), Y(geo(137.5))), color="ink", width=2.2)
    c.path([(X(76), Y(geo(76))), (X(97.5), Y(geo(97.5)))], color="ink", width=1.3, dash="dashed")
    c.path([(X(137.5), Y(geo(137.5))), (X(141), Y(geo(141)))], color="ink", width=1.3, dash="dashed")
    say(c, X(73.4), Y(0.55), "growing cells", color="accent", pos="right")
    c.path([(X(73.0), Y(0.55)), (X(60.6), Y(0.25))], color="accent", width=0.6)
    say(c, X(126.2), Y(1.6), "spores", pos="right")
    c.path([(X(125.8), Y(1.6)), (X(115.5), Y(1.25))], color="ink", width=0.6)
