"""E4, Chapter 13, fig:e4-13-summary (summary.md). The events of the chapter on a line of time, and four ways from a find to a number."""

import numpy as np

from _e4_13 import CLEAR, CODE, CRETA, JURA, STONE, TRIAS, bone, box, curve, early_ichthyosaur, oval, periods, put, rings, say, ticks, tint, w, when  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6
at = when(0.2, 5.1, 252, 66)


@figure("e4-13-summary", size=(W, H), aspect="equal",
        alt="Above, a line of time from 252 to 66 million years ago with first dinosaurs at about 230, line of mammals at 225, first birds at about 150 and first flowers at 140 to 130. Below, four fields: one jaw, two girths, rings in a tooth, five limits.")
def page(c):
    c.view(0, W, 0, H)
    periods(c, at, 2.4, 3.3, [("Triassic", 251.9, 201.4, TRIAS), ("Jurassic", 201.4, 143.1, JURA), ("Cretaceous", 143.1, 66, CRETA)], 3.45)
    for words, t, y, pos in (("first dinosaurs", 230, 3.17, 1), ("line of mammals", 225, 2.96, 1), ("first birds", 150, 2.76, 1), ("first flowers", 135, 2.55, 1)):
        if t == 135:
            c.segment((at(140), y), (at(130), y), color="ink", width=1.4)
            for u in (140, 130):
                c.segment((at(u), y - 0.05), (at(u), y + 0.05), color="ink", width=1.4)
        c.circle((at(t), y), 0.055, fill="accent", color="ink", width=0.6, n=24)
        d = 0.18 if t == 135 else 0.1
        say(c, at(t) + pos * d, y, words, pos="right" if pos > 0 else "left")
    ticks(c, at, 2.4, [250, 200, 150, 100], words_y=2.08)
    # four fields
    say(c, W / 2, 1.8, "from a find to a number")
    wide = (W - 0.1) / 4
    x = [0.05 + wide * (k + 0.5) for k in range(4)]
    for k in range(4):
        box(c, x[k] - wide / 2 + 0.03, x[k] + wide / 2 - 0.03, 0.05, 1.64, None, "muted", 0.8)
    for k, words in enumerate(("one jaw", "two girths", "rings in a tooth", "five limits")):
        say(c, x[k], 1.49, words)
    for k, words in enumerate((["about 25 m,", "same build?"], ["36 tonnes,", "a quarter off"], ["14 years", "or more"], ["same genes,", "five ages"])):
        say(c, x[k], 0.38, words)
    s = 1.06
    q = lambda pts: put(pts, x[0] - 0.51 * s, 0.98, s)  # noqa: E731
    c.polygon(q(early_ichthyosaur()), fill=CLEAR, color="ink", width=0.7, dash="dashed")
    c.polygon(q(curve([(0.79, -0.036), (0.81, -0.012), (0.85, -0.01), (0.89, -0.012), (0.85, -0.028)], closed=True)), fill="accent", color="ink", width=0.6)
    for d in (-0.24, 0.24):
        bone(c, (x[1] + d, 1.24), (x[1] + 0.8 * d, 0.66), 0.1, tint("muted", 0.75), width=0.8, end=1.9)
        c.polygon(oval(x[1] + 0.9 * d, 0.97, 0.13, 0.045), fill=None, color="accent", width=1.8)
    rings(c, x[2], 0.96, 0.17, 0.38, 14, width=0.4)
    for k, (a, b) in enumerate(((130.5, 129.4), (155.3, 145.0), (174.7, 163.5), (250.6, 201.9), (288.4, 226.9))):
        f = when(x[3] - 0.5, x[3] + 0.5, 295, 115)
        box(c, f(a), f(b), 1.27 - 0.14 * k - 0.04, 1.27 - 0.14 * k + 0.04, tint("accent", 0.2), "ink", 0.6)
