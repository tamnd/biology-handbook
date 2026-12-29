"""A2, Chapter 8, fig:a2-08-meal-curves (section 3). Glucose after two breakfasts in the same 20 people, from data/A2/meal-curves."""

import numpy as np

from _a2_08 import PALE, Plot, meals, say, w
from bhb.figlib import figure

W, H = w(1), 2.7


@figure("a2-08-meal-curves", size=(W, H), aspect="equal",
        alt="Two plots side by side with the same axes: minutes after the first bite from minus 30 to 120, and glucose from 3 to 9 millimoles per litre. Panel "
            "a, cereal with milk: the mean runs flat at 4.8, rises from minute 15, has its top of 6.8 at 50 minutes and is back at 4.8 at 120, in a wide grey "
            "band. Panel b, bread with peanut butter: from 4.6 to a top of 5.8 at 45 minutes and 5.0 at the end, in a narrower band.")
def curves(c):
    c.view(0, W, 0, H)
    data = meals()
    for x0, name, title, top, when in ((0.38, "cereal", "(a)~cereal with milk", "6.8", 50), (3.05, "bread", "(b)~bread, peanut butter", "5.8", 45)):
        say(c, x0 - 0.36, H - 0.11, title, pos="right")
        f = Plot(c, (-30, 120), (3, 9), (x0, 0.50, x0 + 2.05, H - 0.62))
        d = data[name]
        d = d[(d[:, 0] >= -30) & (d[:, 0] <= 120)]
        c.polygon([f(m, v) for m, v in zip(d[:, 0], d[:, 2], strict=True)] + [f(m, v) for m, v in zip(d[::-1, 0], d[::-1, 3], strict=True)], fill=PALE, color=None)
        c.path([f(0, 3), f(0, 9)], color="muted", width=0.7, dash="dashed")
        f.axes((-30, 0, 30, 60, 90, 120), (3, 5, 7, 9), "minutes after the first bite", "mmol/L" if name == "cereal" else "", xname=lambda v: f"${v}$")
        f.line(d[:, 0], d[:, 1], color="accent", width=2.0)
        k = int(np.argmax(d[:, 1]))
        assert d[k, 0] == when and f"{d[k, 1]:.1f}" == top
        c.circle(f(d[k, 0], d[k, 1]), 0.04, fill="accent", color="white", width=0.6, n=20)
    f = Plot(c, (-30, 120), (3, 9), (0.38, 0.50, 2.43, H - 0.62))
    say(c, *f(80, 8.35), "middle half", pos="right")
    c.path([f(79, 8.3), f(64, 7.6)], color="ink", width=0.6)
    say(c, *f(3, 3.55), "mean", pos="right")
    c.path([f(18, 3.8), f(24, 5.55)], color="ink", width=0.6)
