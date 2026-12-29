"""F5, Chapter 16, fig:f5-16-log-or-ln (02-rebuild-a-sunflower-of-1919.md). The twelve mean heights of Reed and Holland
[reed1919] with their curve, and the same equation read with the natural logarithm."""

import math

import numpy as np

from _f5_16 import CODE, HALF, SLOPE, TOP, Plot, heights, logistic, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.05


@figure("f5-16-log-or-ln", size=(W, H), aspect="equal",
        alt="Mean height in centimetres from 0 to 280 against days from 0 to 90. Twelve dots rise in an S from 18 on day"
            " 7 to 254.5 on day 84. A solid line, named common logarithm, runs close to the dots, a little below them"
            " between day 14 and day 28. A dashed line, named natural logarithm, is much flatter: 49 on day 0, 111 on"
            " day 28, 227 on day 84. The two lines cross at day 34, at 127 centimetres.")
def log_or_ln(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0, 90), (0, 280), (0.5, 0.5, 3.95, 2.6))
    f.axes((0, 20, 40, 60, 80), (0, 50, 100, 150, 200, 250), "days", "mean height above the mark, cm")
    t = np.linspace(0, 90, 61)
    common = logistic(t, rate=SLOPE * math.log(10), half=HALF)
    natural = logistic(t, rate=SLOPE, half=HALF)
    assert round(float(natural[0])) == 49 and abs(float(logistic(28, rate=SLOPE, half=HALF)) - 111) < 1
    f.line(t, common, color="accent", width=1.6)
    f.line(t, natural, color="ink", width=1.4, dash="dashed")
    c.text((f(90, 0)[0] + 0.06, f(0, common[-1])[1] + 0.02), "common logarithm", pos="right")
    c.text((f(90, 0)[0] + 0.06, f(0, natural[-1])[1] - 0.04), "natural logarithm", pos="right")
    for d, h in zip(*heights(), strict=True):
        c.point(f(d, h), color="ink", r=2.0)
