"""F12, Chapter 12, fig:f12-12-summary (summary.md). The stairs, the top and the weeks after."""

import numpy as np

from _f12_12 import REST, SHADE, TOP, after, climbing, drop, head, heart, say, w
from bhb.figlib import figure

W, H, LOW = w(1), 2.20, 0.30
A, B = 2.10, 3.62


@figure("f12-12-summary", size=(W, H - LOW), aspect="equal",
        alt="Three panels. On the stairs: a leg on a step, with oxygen and sugar going in, and carbon dioxide and heat coming out. At the top: a pulse that rises and slides back, and a drop of sweat. Over weeks: "
            "three hearts, with 129 before, 164 after bed and 115 after training.")
def summary(c):
    c.view(0, W, LOW, H)
    for x in (A, B):
        c.segment((x, LOW + 0.04), (x, H - 0.06), color="light", width=0.8)
    head(c, A / 2, H - 0.13, "On the stairs")
    head(c, (A + B) / 2, H - 0.13, "At the top")
    head(c, (B + W) / 2, H - 0.13, "Over weeks")
    # the leg, what goes in and what comes out
    climbing(c, 1.00, 0.98, 0.56, 0.9)
    say(c, 0.04, 1.80, "oxygen", pos="right")
    say(c, 0.04, 1.62, "sugar", pos="right")
    c.arrow((0.52, 1.62), (0.84, 1.55), color="ink", width=1.5)
    c.arrow((1.16, 1.52), (1.40, 1.69), color="ink", width=1.5)
    say(c, A - 0.08, 1.80, "carbon dioxide", pos="left")
    c.arrow((1.28, 1.36), (1.60, 1.27), color="accent", width=1.8)
    say(c, A - 0.08, 1.24, "heat", pos="left", color="accent")
    # the pulse and a drop
    x0, x1, y0 = A + 0.14, B - 0.14, 0.86
    t = np.linspace(-1, 6, 120)
    up = REST + (TOP - REST) * (1 - np.exp(-2.2 * (t + 1))) / (1 - np.exp(-2.2))
    v = np.where(t < 0, up, after(np.maximum(t, 0)))
    x = x0 + 0.12 + (x1 - x0 - 0.12) * (t + 1) / 7
    y = y0 + 0.72 * (v - REST) / (TOP - REST)
    c.path(np.vstack([[(x0, y0)], np.stack([x, y], axis=1)]), color="accent", width=2.0)
    c.segment((x0, y0 - 0.05), (x1, y0 - 0.05), color="ink", width=1.0)
    drop(c, x1 - 0.20, 1.52, 0.36, fill=SHADE)
    say(c, (A + B) / 2, 0.64, "the pulse and the")
    say(c, (A + B) / 2, 0.46, "breath slide back")
    # three hearts at one and the same task
    for y, n, words, s in ((1.66, 129, "before", 0.30), (1.24, 164, "after bed", 0.24), (0.82, 115, "after training", 0.36)):
        heart(c, B + 0.24, y, s, fill="accent" if n == 164 else SHADE)
        say(c, B + 0.48, y, str(n), pos="right")
        say(c, B + 0.80, y, words, pos="right")
    say(c, (B + W) / 2, 0.46, "beats a minute")
