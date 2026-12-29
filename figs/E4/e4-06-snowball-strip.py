"""E4, Chapter 6, fig:e4-06-snowball-strip (02-a-white-planet.md). Four steps of a snowball Earth.

The steps follow Hoffman and co-workers (2017). The land is an invented sketch and no map; the bars of carbon dioxide only say
low, rising, high and falling."""

import numpy as np

from _e4_06 import CODE, globe, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.55
PANELS = 4           # one panel for each step of mech:e4-06-into-the-snowball-and-out
R = 0.5


def sun(c, x, y, back):
    """Three rays of sunlight from the upper left; `back` of them are thrown back."""
    for k in range(3):
        a = np.radians(118 + 20 * k)
        p = np.array([x + R * np.cos(a), y + R * np.sin(a)])
        c.arrow(tuple(p + 0.3 * np.array([-0.45, 0.9])), tuple(p + 0.03 * np.array([-0.45, 0.9])), color="series3", width=1.3)
        if k < back:
            c.arrow(tuple(p + np.array([0.05, 0.04])), tuple(p + np.array([0.22, 0.26])), color="series3", width=1.3)


def gauge(c, x, level, change=0):
    c.polygon([(x - 0.4, 0.62), (x + 0.4, 0.62), (x + 0.4, 0.74), (x - 0.4, 0.74)], fill="white", color="ink", width=0.7)
    c.polygon([(x - 0.4, 0.62), (x - 0.4 + 0.8 * level, 0.62), (x - 0.4 + 0.8 * level, 0.74), (x - 0.4, 0.74)], fill=tint("series2", 0.3), color="ink", width=0.7)


@figure("e4-06-snowball-strip", size=(W, H), aspect="equal",
        alt="Four globes in a row, each with rays of sunlight and a bar for the carbon dioxide in the air. In a white caps reach from the poles to 60 degrees and one of three rays is thrown"
            " back; the bar is short. In b the caps reach to 30 degrees and two rays are thrown back. In c the whole globe is white, all three rays are thrown back, two volcanoes"
            " give off gas, and the bar grows. In d the caps are small, no ray is thrown back, and the bar is long.")
def strip(c):
    c.view(0, W, 0, H)
    xs, y = (0.68, 2.0, 3.32, 4.62), 1.42
    for x, ice, back, level in zip(xs, (60, 30, 0, 72), (1, 2, 3, 0), (0.1, 0.1, 0.55, 0.9), strict=True):
        sun(c, x, y, back)
        globe(c, x, y, R, ice=ice)
        gauge(c, x, level)
    # the ice moves on
    for x, a in ((2.0, 28),):
        for s in (1, -1):
            for dx in (-0.2, 0.2):
                c.arrow((x + dx, y + s * R * np.sin(np.radians(a)) - s * 0.02), (x + dx, y + s * 0.07), color="series1", width=1.6)
    # volcanoes
    x = 3.32
    for dx, dy in ((-0.17, 0.04), (0.26, -0.12)):
        p = np.array([x + dx, y + dy])
        c.polygon([p + (-0.075, -0.06), p + (-0.02, 0.05), p + (0.02, 0.05), p + (0.075, -0.06)], fill=tint("ink", 0.35), color="ink", width=0.6)
        for r, (u, v) in ((0.03, (0.0, 0.1)), (0.04, (0.03, 0.16)), (0.05, (0.075, 0.235))):
            c.circle(tuple(p + (u, v)), r, fill=tint("series2", 0.55), color="ink", width=0.4, n=24)
    for x, t in zip(xs, ("(a)~ice grows", "(b)~no way back", "(c)~all white", "(d)~the thaw"), strict=True):
        say(c, x, 0.28, t)
    say(c, W / 2, 0.06, "bars: carbon dioxide in the air")
