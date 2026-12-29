"""F5, Chapter 16, fig:f5-16-step-size (04-the-same-rule-on-another-machine.md). Version 1.0 of the sunflower, exact and in
straight steps of seven days and of one day."""

import numpy as np

from _f5_16 import CODE, Plot, logistic, straight, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.05


@figure("f5-16-step-size", size=(W, H), aspect="equal",
        alt="Two panels. a, height in centimetres from 0 to 280 against days from 0 to 84. The solid line is the exact"
            " curve. A dashed line with corners, straight steps of 7 days, runs far below it from day 14 to day 63, and"
            " comes near it at day 84. A dotted line, straight steps of 1 day, runs a little below the solid line. A small"
            " frame lies round day 28. b, the inside of this frame, from day 26 to day 30: on day 28 the solid line is at"
            " 90, the dotted line at 85 and the dashed line at 61.")
def step_size(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0, 84), (0, 280), (0.5, 0.5, 2.75, 2.45))
    f.axes((0, 28, 56, 84), (0, 100, 200), "days", "height, cm", over=0.08)
    t = np.linspace(0, 84, 57)
    week, day = straight(7, 84), straight(1, 84)
    assert abs(week[1][4] - 61.45) < 0.01 and abs(day[1][28] - 84.86) < 0.01
    f.line(t, logistic(t), color="accent", width=1.6)
    f.line(*day, color="ink", width=1.4, dash="dotted")
    f.line(*week, color="ink", width=1.2, dash="dashed")
    g = Plot(c, (26, 30), (50, 105), (3.35, 0.5, 4.2, 2.45))
    a, b = f(24, 46), f(32, 109)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color="muted", width=0.8)
    c.text((0.02, 2.95), "(a)~the whole summer", pos="right")
    c.text((3.0, 2.95), "(b)~round day 28", pos="right")
    g.axes((26, 28, 30), (60, 80, 100), "days", "height, cm", over=0.08)
    s = np.linspace(26, 30, 9)
    g.line(s, logistic(s), color="accent", width=1.6)
    g.line(day[0][26:31], day[1][26:31], color="ink", width=1.4, dash="dotted")
    slope = (week[1][5] - week[1][4]) / 7
    low = [week[1][4] - 2 * (week[1][4] - week[1][3]) / 7, week[1][4], week[1][4] + 2 * slope]
    g.line([26, 28, 30], low, color="ink", width=1.2, dash="dashed")
    x = g(30, 0)[0] + 0.12
    c.text((x, g(0, float(logistic(30)))[1] + 0.02), "exact", pos="right", color="accent")
    c.text((x, g(0, day[1][30])[1] - 0.02), "steps of 1 day", pos="right")
    c.text((x, g(0, low[2])[1]), "steps of 7 days", pos="right")
