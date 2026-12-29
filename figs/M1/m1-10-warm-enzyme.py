"""M1, Chapter 10, fig:m1-10-warm-enzyme (section 6). The rate of an imagined enzyme against the temperature. The numbers are made up."""

import numpy as np

from _m1_10 import GREY, Plot, say, w
from bhb.figlib import figure

W, H = w(0.9), 3.05


def whole(t):
    """The rate if the enzyme stayed whole: a factor of 1.7 for ten degrees, and 20 at 20 degrees."""
    return 20 * 1.7 ** ((t - 20) / 10)


def rate(t):
    return whole(t) / (1 + np.exp((t - 57) / 2.2))


@figure("m1-10-warm-enzyme", size=(W, H), aspect="equal",
        alt="A plot of the rate of an enzyme against the temperature from 0 to 80 degrees Celsius. A plum curve climbs slowly from the left, reaches its top near "
            "52 degrees and falls steeply to nearly nothing at about 70 degrees. A dashed line goes on climbing from the middle of the curve and shows what "
            "the rate would be if the enzyme stayed whole. Words mark the two parts: faster steps on the left, unfolding on the right.")
def warm(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0.56, 0.50, 4.40, 2.66), (0, 80), (0, 130))
    f.frame([(k, str(k)) for k in range(0, 81, 20)], [(k, str(k)) for k in (0, 20, 40, 60, 80, 100, 120)], over=0.16)
    t = np.linspace(44, 20 + 10 * np.log(130 / 20) / np.log(1.7), 40)
    c.path([f(a, whole(a)) for a in t], color=GREY, width=1.3, dash="dashed")
    t = np.linspace(0, 79, 220)
    c.path([f(a, rate(a)) for a in t], color="protein", width=2.2)
    say(c, 0.10, H - 0.10, "rate", pos="right", gap=0)
    say(c, f(40, 0)[0], 0.12, "temperature in °C")
    say(c, f(4, 0)[0], f(0, 62)[1], "faster steps", pos="right", gap=0)
    say(c, f(63.5, 0)[0], f(0, 62)[1], "unfolding", pos="right", gap=0)
