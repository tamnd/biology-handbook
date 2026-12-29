"""A2, Chapter 16, fig:a2-16-two-ways-to-39 (section 3). In a run the body leaves the set point, and in a fever the set point leaves the body. Curves drawn by hand."""

import numpy as np

from _a2_16 import GREY, Plot, line, say, w
from bhb.figlib import figure

W, H = w(1), 2.75


@figure("a2-16-two-ways-to-39", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two panels with time along the bottom and temperature from 36 to 40 degrees upward. In each a dashed line is the set point and a red line is the body. "
            "Panel a, a run: the dashed line stays flat at 37, the red line rises to 39 during the run and falls back after it, with the words too warm, sweat. "
            "Panel b, a fever: the dashed line jumps from 37 to 39, stays, and drops back later. The red line climbs slowly to 39 behind it, with the words too cold, "
            "shiver, and falls slowly after the drop, with the words too warm, sweat.")
def ways(a, b):
    for c in (a, b):
        c.view(0, 2.55, 0, 2.35)
        q = Plot(c, (0.32, 0.30, 2.50, 1.98), (0, 10), (36, 40))
        q.frame(yt=(36, 37, 38, 39, 40), yname="°C")
        say(c, 2.50, 0.14, "time", pos="left")
        c.q = q
    P = a.q.at
    a.path([P(0, 37), P(10, 37)], color="ink", width=1.4, dash="dashed")
    line(a, P(0, 37.03), P(1.2, 37.1), P(2.4, 38.0), P(3.6, 38.8), P(5.0, 39.0), P(6.0, 39.0), color="accent", width=2.2)
    line(a, P(6.0, 39.0), P(6.7, 38.6), P(7.8, 37.6), P(9.0, 37.12), P(10, 37.05), color="accent", width=2.2)
    say(a, *P(4.2, 39.45), "too warm: sweat")
    say(a, *P(3.6, 36.55), "set point"); say(a, *P(8.45, 38.35), "body", color="accent")
    a.caption = "a run"
    P = b.q.at
    b.path([P(0, 37), P(1.0, 37), P(1.0, 39), P(6.4, 39), P(6.4, 37), P(10, 37)], color="ink", width=1.4, dash="dashed")
    line(b, P(0, 36.97), P(1.0, 36.97), P(1.8, 37.4), P(2.9, 38.3), P(4.0, 38.85), P(5.0, 38.95), P(6.4, 38.95), color="accent", width=2.2)
    line(b, P(6.4, 38.95), P(7.1, 38.5), P(8.0, 37.7), P(9.0, 37.15), P(10, 37.05), color="accent", width=2.2)
    say(b, *P(3.55, 39.45), "set point"); say(b, *P(4.35, 37.72), "too cold:"); say(b, *P(4.35, 37.36), "shiver")
    say(b, *P(8.75, 38.95), "too warm:"); say(b, *P(8.75, 38.59), "sweat")
    b.caption = "a fever"
