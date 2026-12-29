"""E4, Chapter 16, fig:e4-16-summary (summary.md). The chapter in four fields."""

import numpy as np

from _e4_16 import GREY, box, latimeria, line, say, tint, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.5


@figure("e4-16-summary", size=(W, H), aspect="equal",
        alt="A page in four fields. Count with care: a curve that climbs and flattens under a dashed line; more finds, more kinds. Five losses: a row of low bars with five high groups; 17 of 100 genera, "
            "83 in quiet times. A fish that lasted: the outline of Latimeria; some traits slow, others not. No arrow: counters stacked beside a wall; the crowd spreads, the smallest stay.")
def summary(c):
    c.view(0, W, 0, H)
    mx, my = W / 2, H / 2
    line(c, (mx, 0.08), (mx, H - 0.08), color="muted", width=0.8)
    line(c, (0.05, my), (W - 0.05, my), color="muted", width=0.8)
    for x, y, t in ((0.08, H - 0.14, "count with care"), (mx + 0.12, H - 0.14, "five losses"), (0.08, my - 0.18, "a fish that lasted"), (mx + 0.12, my - 0.18, "no arrow")):
        say(c, x, y, t, pos="right", color="mutedtext")
    # a curve that climbs and flattens
    x0, y0 = 0.35, 2.17
    line(c, (x0, 3.12), (x0, y0), (2.35, y0), width=1.0)
    line(c, (x0, 3.02), (2.35, 3.02), color="muted", width=1.0, dash="dashed")
    t = np.linspace(0, 1, 60)
    c.path(np.stack([x0 + 1.95 * t, y0 + 0.85 * (1 - np.exp(-3.6 * t))], axis=1), color="accent", width=2.0)
    say(c, 1.33, 1.98, "more finds, more kinds")
    # five losses
    x0, y0 = mx + 0.25, 2.32
    line(c, (x0, y0), (x0 + 2.15, y0), width=1.0)
    for k, h in enumerate((0.12, 0.10, 0.55, 0.30, 0.08, 0.13, 0.10, 0.38, 0.42, 0.09, 0.12, 0.07, 0.10, 0.70, 0.10, 0.08, 0.45, 0.09, 0.11, 0.06, 0.10, 0.07, 0.12, 0.50, 0.08, 0.05, 0.09, 0.07)):
        box(c, x0 + 0.03 + 0.075 * k, y0, x0 + 0.09 + 0.075 * k, y0 + h, "accent" if h > 0.2 else GREY, color=None)
    say(c, mx + W / 4, 2.145, ["17 of 100 genera,", "83 in quiet times"])
    # the fish
    latimeria(c, 0.22, 0.86, 2.2, width=0.7)
    say(c, 1.33, 0.25, "some traits slow, others not")
    # the counters beside a wall
    x0 = mx + 0.40
    ph.wall(c, x0, 0.52, 1.32, side="left", depth=0.08, gap=0.1)
    for k, n in enumerate((6, 4, 4, 1, 1)):
        for i in range(n):
            c.circle((x0 + 0.09 + 0.36 * k + 0.115 * (i // 6), 0.57 + 0.125 * i), 0.055, fill=tint("water", 0.55), color="ink", width=0.6, n=24)
    say(c, mx + W / 4, 0.3325, ["the crowd spreads,", "the smallest stay"])
