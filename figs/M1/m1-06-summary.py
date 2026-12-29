"""M1, Chapter 6, fig:m1-06-summary (summary.md). The four things to keep: the sequence is enough, oily inside, a small balance, all or none."""

import numpy as np

from _m1_06 import Plot, balance, beads, head, hexagon, inch, say, share_open, w, wander
from bhb.figlib import figure, tint

W, H = w(1), 2.1
EDGES = [(0.02 + 1.325 * k, 1.27 + 1.325 * k) for k in range(4)]


def enough(c, x):
    beads(c, wander((x, 1.42), 0.105, 5, bend=0.9, box=(9.5, 4.2)), 0.034, width=1.1)
    c.arrow((x + 0.07, 0.94), (x + 0.07, 1.14), width=1.2)
    c.arrow((x - 0.07, 1.14), (x - 0.07, 0.94), width=1.2)
    beads(c, hexagon((x, 0.65), 0.105), 0.036, width=1.1)
    say(c, x, 0.18, "and back again")


def inside(c, x):
    beads(c, hexagon((x, 1.02), 0.225), 0.078, width=1.8)
    say(c, x, 0.18, "water outside")


def small(c, x):
    dh, ts, dg = balance(25)
    k = 1.25 / dh
    for u, v, col in ((-0.27, dh, "series1"), (0.27, ts, "series2")):
        c.polygon([(x + u - 0.19, 0.38), (x + u + 0.19, 0.38), (x + u + 0.19, 0.38 + k * v), (x + u - 0.19, 0.38 + k * v)], fill=tint(col, 0.55), color=col, width=0.9)
    c.polygon([(x + 0.08, 0.38 + k * ts), (x + 0.46, 0.38 + k * ts), (x + 0.46, 0.38 + k * dh), (x + 0.08, 0.38 + k * dh)], fill=tint("series3", 0.25), color="series3", width=0.9)
    say(c, x, 0.18, "little left over")


def none(c, x):
    f = Plot(c, (x - 0.48, 0.42, x + 0.44, 1.52), (40, 84), (0, 1))
    f.frame([], [], over=0.08)
    t = np.linspace(40, 84, 120)
    c.path([f(a, b) for a, b in zip(t, share_open(t, 62.1, 113.7), strict=True)], color="series1", width=2.0)
    say(c, x, 0.18, "one steep step")


@figure("m1-06-summary", size=(W, H), aspect="equal",
        alt="Four panels. The chain: an open chain of beads above and the folded chain below, with one arrow down and one up. The core: a folded chain with its seven filled "
            "beads inside. The balance: a tall bar beside one nearly as tall, with a short green piece on top that makes them equal. The melting: a curve in the shape of a steep S.")
def summary(c):
    inch(c)
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The chain", "The core", "The balance", "The melting"), (enough, inside, small, none), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
