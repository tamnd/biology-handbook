"""F7, Chapter 8, fig:f7-08-calibration-line. The line of the home lab, with simulated data (seed 8)."""

import numpy as np
from _f7_08 import CODE, Chart, inch, say  # noqa: F401
from bhb.figlib import figure

# simulated data: five rounds, each with a cup of 0, 1, 2, 3 and 4 spoons, and one unknown cup
ROUNDS = [
    [-0.01, 0.115, 0.237, 0.367, 0.473],
    [0.002, 0.118, 0.255, 0.378, 0.503],
    [0.01, 0.126, 0.255, 0.382, 0.487],
    [0.009, 0.126, 0.26, 0.363, 0.49],
    [0.007, 0.128, 0.235, 0.373, 0.491]]
UNKNOWN = [0.319, 0.32, 0.323, 0.305, 0.335]


@figure(
    "f7-08-calibration-line",
    size=(5.0, 3.1),
    alt=(
        "A chart of the absorbance against the spoons of blue stock in the cup, from 0 to 4. Five points stand "
        "close together over each whole number, and a straight line runs through them from 0 to about 0.5. A dashed "
        "line leads from the absorbance of the unknown cup to the line and down to about 2.6 spoons. A short bar on "
        "the lower axis shows its interval."
    ))
def calibration_line(c):
    inch(c)
    y = np.array(ROUNDS)
    x = np.tile(np.arange(5), (5, 1))
    b, a = np.polyfit(x.ravel(), y.ravel(), 1)
    g = Chart(c, (0.5, 0.5), 3.9, 2.2, (-0.3, 4.4), (0, 0.6))
    g.axes(range(5), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), "spoons of stock in the cup", "absorbance for red light")
    c.segment(g(-0.05, a - 0.05 * b), g(4.3, a + 4.3 * b), color="accent", width=1.3)
    for r in range(5):
        for k in range(5):
            u, v = g(k + 0.06 * (r - 2), y[r, k])
            c.point((u, v), r=1.9, hollow=True)
    y0 = float(np.mean(UNKNOWN))
    x0 = (y0 - a) / b
    s = np.sqrt(np.sum((y - a - b * x) ** 2) / 23)
    half = 2.07 * s / b * np.sqrt(1 / 5 + 1 / 25 + (x0 - 2) ** 2 / 50)
    c.segment(g(-0.3, y0), g(x0, y0), color="muted", width=1.0, dash="dashed")
    c.arrow(g(x0, y0), g(x0, 0.015), color="muted", width=1.0, dash="dashed")
    c.segment(g(x0 - half, 0.0), g(x0 + half, 0.0), color="accent", width=4.0)
    say(c, g(0.75, 0)[0], g(0, y0 + 0.035)[1], "unknown cup")
    say(c, g(x0 + 0.12, 0)[0], g(0, 0.06)[1], "its interval", pos="right")
