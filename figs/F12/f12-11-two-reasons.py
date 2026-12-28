"""F12, Chapter 11, fig:f12-11-two-reasons (section 2). The time awake and the clock through a day and a night: a drawing of the idea, with no numbers upright."""

import numpy as np

from _f12_11 import NIGHT, clock, sack, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
X0, X1 = 0.32, W - 0.98
Y0, Y1 = 0.62, 2.62


def x_of(h):
    """The place of an hour after 7:00."""
    return X0 + (X1 - X0) * h / 24


@figure("f12-11-two-reasons", size=(W, H), aspect="equal",
        alt="A chart from 7 in the morning to 7 the next morning. A line called the sack rises until 11 at night and falls during the night. A line called the helper "
            "is highest at about 9 in the evening and lowest at about 4 at night. A mark stands at 3 in the afternoon. The night is shaded.")
def two_reasons(c):
    c.view(0, W, 0, H)
    c.polygon([(x_of(16), Y0), (x_of(24), Y0), (x_of(24), Y1), (x_of(16), Y1)], fill=NIGHT, color=None)
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.9)
    c.arrow((X0, Y0), (X0, Y1 + 0.06), color="ink", width=0.9)
    for h, words in ((0, "7:00"), (4, "11:00"), (8, "15:00"), (12, "19:00"), (16, "23:00"), (20, "3:00"), (24, "7:00")):
        c.segment((x_of(h), Y0), (x_of(h), Y0 - 0.06), color="ink", width=0.9)
        say(c, x_of(h), Y0 - 0.18, words)
    say(c, x_of(20), 0.17, "asleep")
    say(c, x_of(8), 0.17, "awake")
    # the sack fills nearly evenly while awake and runs out in sleep, fast at first; it is as full at the end as at the start
    a, b = np.linspace(0, 16, 80), np.linspace(16, 24, 60)
    up = 0.12 + 0.88 * (1 - np.exp(-a / 60)) / (1 - np.exp(-16 / 60))
    down = 0.12 ** ((b - 16) / 8)
    v = np.concatenate([up, down])
    c.path(np.stack([x_of(np.concatenate([a, b])), Y0 + 0.10 + 1.72 * v], axis=1), color="ink", width=2.0)
    # the helper: highest at 21:00 (14 h), lowest at 4:00 (21 h); the way up takes 17 h, the way down 7 h
    h = np.linspace(0, 24, 200)
    u = np.where(h < 14, (h + 3) / 17, np.where(h < 21, 1 - (h - 14) / 7, (h - 21) / 17))
    z = ((1 - np.cos(np.pi * u)) / 2) ** 1.6
    c.path(np.stack([x_of(h), Y0 + 0.10 + 1.35 * z], axis=1), color="accent", width=2.0)
    c.segment((x_of(8), Y0), (x_of(8), Y1 - 0.12), color="ink", width=0.9, dash="dashed")
    say(c, x_of(8), Y1 + 0.02, "the weak hour")
    sack(c, X1 + 0.50, 1.90, 0.52, 0.9)
    say(c, X1 + 0.50, 1.74, "the sack")
    clock(c, X1 + 0.50, 1.22, 0.21, 9, 0, 0.8, hand="accent")
    say(c, X1 + 0.50, 0.86, "the helper", color="accent")
