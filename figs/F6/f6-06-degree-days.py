"""F6, Chapter 6, fig:f6-06-degree-days (02-the-test-before-the-code.md). One day of maize weather in two readings."""

import numpy as np

from _f6_06 import head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.72
LOW, HIGH, BASE = 4, 20, 10
Y0, UP = 0.72, 0.074          # the page height of 0 °C, and inches for one degree
WIDE = 1.95


def temperature(h):
    """The sketch: coldest at 4:00, warmest at 16:00."""
    return (LOW + HIGH) / 2 - (HIGH - LOW) / 2 * np.cos(2 * np.pi * (h - 4) / 24)


def panel(c, x0, warm_only, title, sums, answer):
    def q(h, t):
        return np.stack([x0 + WIDE * np.asarray(h, float) / 24, Y0 + UP * np.broadcast_to(t, np.shape(h))], axis=1)

    h = np.linspace(0, 24, 241)
    t = temperature(h)
    up, down = t >= BASE, t < BASE
    c.polygon(np.vstack([q(h[up], t[up]), q(h[up][::-1], BASE)]), fill=tint("series2", 0.62), color=None)
    for part in (h < 12, h >= 12):
        k = down & part
        if not warm_only and k.sum() > 2:
            c.polygon(np.vstack([q(h[k], t[k]), q(h[k][::-1], BASE)]), fill=tint("series1", 0.70), color=None)
    c.path(q(h, t), color="ink", width=1.4)
    c.path(q([0, 24], BASE), color="ink", width=0.9, dash="dashed")
    c.path([(x0, Y0 + UP * 22.5), (x0, Y0), (x0 + WIDE, Y0)], color="ink", width=0.7)
    for v in (0, 4, 10, 20):
        c.segment((x0 - 0.035, Y0 + UP * v), (x0, Y0 + UP * v), color="ink", width=0.7)
        if x0 < W / 2:
            say(c, x0 - 0.05, Y0 + UP * v, str(v), pos="left")
    for v in (0, 12, 24):
        c.segment((x0 + WIDE * v / 24, Y0), (x0 + WIDE * v / 24, Y0 - 0.035), color="ink", width=0.7)
        say(c, x0 + WIDE * v / 24, Y0 - 0.12, str(v))
    head(c, x0 + WIDE * 16 / 24, Y0 + UP * 14.2, "$+$")
    if not warm_only:
        head(c, x0 + WIDE * 4 / 24, Y0 + UP * 7.7, r"$-$")
    say(c, x0 + WIDE / 2, H - 0.14, title)
    head(c, x0 + WIDE / 2, 0.14, answer)


@figure("f6-06-degree-days", size=(W, H), aspect="equal",
        alt="Two graphs of the temperature over the same 24 hours, with a dashed line at the base of 10 degrees. The temperature falls to 4 at night and rises to 20 in the day. In graph a, the cold counts against the warmth: the area "
            "below the base is shaded and marked with a minus, the area above it with a plus, and the result is 2 degree-days. In graph b, the cold counts as base: only the area above the base is shaded, and the result is 5 degree-days.")
def degree_days(c):
    c.view(0, W, 0, H)
    panel(c, 0.62, False, "(a)~the cold counts against", None, "2 degree-days")
    panel(c, 3.16, True, "(b)~the cold counts as base", None, "5 degree-days")
    say(c, 0.05, Y0 + UP * 22.5 + 0.10, "°C", pos="right")
    say(c, 2.865, Y0 - 0.12, "hour")
    say(c, 2.865, Y0 + UP * BASE, "base")
