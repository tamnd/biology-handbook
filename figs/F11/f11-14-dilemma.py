"""F11, Chapter 14, fig:dilemma. The dilemma of control of David Collingridge (1980) as a sketch, not a measurement."""

import math

from _f11_14 import CODE, mid, w, words  # noqa: F401
from bhb.figlib import figure

X0, X1, Y0, Y1 = 0.35, 4.95, 0.95, 2.85


def rise(t):
    return 0.06 + 0.86 / (1 + math.exp(-7 * (t - 0.5)))


def point(t, v):
    return (X0 + t * (X1 - X0), Y0 + v * (Y1 - Y0))


@figure("f11-14-dilemma", size=(w(1), 3.2), aspect="equal",
        alt="A sketch with time from left to right, from the first idea to daily use. A solid line rises from low to high "
            "and is labelled: what we know about it. A dashed line falls from high to low and is labelled: how easily it "
            "can be changed. They cross in the middle. Three marks stand on the time axis. At the far left: mirror life. "
            "Further right: AI models for biology. Near the middle: orders of DNA. A note reads: a sketch, not a "
            "measurement.")
def dilemma(c):
    c.path([(X0, Y1 + 0.12), (X0, Y0), (X1 + 0.15, Y0)], color="ink", width=1.0, arrow="<->")
    ts = [k / 40 for k in range(41)]
    c.path([point(t, rise(t)) for t in ts], color="ink", width=1.8)
    c.path([point(t, rise(1 - t)) for t in ts], color="ink", width=1.8, dash="dashed")
    words(c, 3.55, 2.98, "what we know about it")
    words(c, 0.95, 2.98, ["how easily it", "can be changed"])
    mid(c, 4.2, 1.92, ["a sketch, not", "a measurement"], color="mutedtext")
    for t, name in ((0.05, ["mirror", "life"]), (0.27, ["AI models", "for biology"]), (0.48, ["orders", "of DNA"])):
        x = X0 + t * (X1 - X0)
        c.path([(x, Y0), (x - 0.07, Y0 - 0.13), (x + 0.07, Y0 - 0.13)], closed=True, color="ink", width=0.9, fill="ink")
        mid(c, x, Y0 - 0.34, name)
    mid(c, 4.55, Y0 - 0.34, ["daily", "use"], color="mutedtext")
    mid(c, (X0 + X1) / 2, 0.18, "time since the first idea", color="mutedtext")
    c.segment(((X0 + X1) / 2 + 0.85, 0.18), ((X0 + X1) / 2 + 1.35, 0.18), color="muted", width=0.9, arrow="->")
