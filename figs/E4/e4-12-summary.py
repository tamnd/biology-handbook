"""E4, Chapter 12, fig:e4-12-summary (summary.md). The cause, the change in the sea and the loss, in three columns, over a bar of time.
The 100 squares stand for 100 species of the sea: 81 ended (stanley2016)."""

import numpy as np

from _e4_12 import AIR, DARK, MELT, box, branching_coral, claraia, layers, say, thermometer, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4


@figure("e4-12-summary", size=(W, H), aspect="equal",
        alt="Three columns joined by arrows. Left: a sheet of melt below layers of rock, and gas that rises. Middle: a thermometer with 8 to 10 degrees warmer, a dark "
            "floor with less oxygen, and acid with a question mark. Right: one hundred squares, 81 dark and 19 bright. Below, a bar of time.")
def summary(c):
    c.view(0, W, 0, H)
    top, low = 3.08, 1.42
    # ---- Siberia
    x0, x1 = 0.01, 1.45
    box(c, x0, low, x1, top, AIR)
    for k, f in enumerate((tint("muted", 0.8), tint("membrane", 0.75), tint("ink", 0.3), tint("muted", 0.7), tint("membrane", 0.82))):
        box(c, x0, low + 0.19 * k, x1, low + 0.19 * (k + 1), f)
    c.segment((x0, low + 0.95), (x1, low + 0.95), color="ink", width=0.7)
    c.path([(0.42, low), (0.42, low + 0.3)], color="ink", width=6)
    c.path([(0.42, low), (0.42, low + 0.3)], color=MELT, width=4.6)
    c.polygon(sh.tube(np.array([(0.2, low + 0.28), (1.26, low + 0.28)]), np.array([0.12, 0.12])), fill=MELT, color="ink", width=0.8)
    for k, (x, y) in enumerate(((0.72, 0.42), (0.78, 0.55), (0.71, 0.69), (0.77, 0.82), (0.72, 0.99), (0.82, 1.1), (0.66, 1.16), (0.9, 1.26), (0.74, 1.32))):
        c.circle((x, low + y), 0.03 + 0.006 * (k % 3), fill="white", color="ink", width=0.6, n=18)
    say(c, 0.2, top - 0.15, "gas", pos="right")
    box(c, x0, low, x1, top, None, "ink", 0.9)
    say(c, 0.73, top + 0.16, r"\textbf{Siberia}")
    # ---- the sea
    x0, x1 = 1.82, 3.42
    box(c, x0, low, x1, top, tint("water", 0.72))
    box(c, x0, low, x1, low + 0.34, DARK)
    layers(c, x0, x1, low, low + 0.34, 4, color="ink", width=0.4)
    thermometer(c, x0 + 0.2, low + 0.82, 0.7, level=0.85)
    say(c, x0 + 0.42, top - 0.22, ["8 to 10 °C", "warmer"], pos="right")
    say(c, x0 + 0.42, low + 0.92, "acid?", pos="right", color="mutedtext")
    say(c, (x0 + x1) / 2, low + 0.57, "less oxygen")
    for u, t in ((0.35, 8), (0.8, 175), (1.25, -10)):
        claraia(c, x0 + u, low + 0.35, 0.17, turn=t, fine=False, width=0.6)
    box(c, x0, low, x1, top, None, "ink", 0.9)
    say(c, (x0 + x1) / 2, top + 0.16, r"\textbf{the sea}")
    # ---- one hundred species
    x0, s = 3.8, 0.137
    for k in range(100):
        x, y = x0 + (k % 10) * s, low + 1.66 - (k // 10 + 1) * s
        box(c, x, y, x + s * 0.8, y + s * 0.8, tint("ink", 0.25) if k < 81 else tint("rna", 0.2), "ink" if k < 81 else "rna", 0.4)
    say(c, x0 + 5 * s, top + 0.16, r"\textbf{100 species}")
    box(c, x0, low + 0.03, x0 + 0.11, low + 0.14, tint("rna", 0.2), "rna", 0.4)
    say(c, x0 + 0.17, low + 0.085, "19 lived, 81 ended", pos="right")
    for a, b in ((1.49, 1.78), (3.46, 3.75)):
        c.arrow((a, 2.25), (b, 2.25), color="ink", width=1.8)
    # ---- the time after
    y = 0.62

    def at(t):
        return 0.35 + (251.9 - t) * 4.55 / 10.9
    c.path([(0.05, y), (W - 0.03, y)], color="ink", width=1.0, arrow="->")
    box(c, at(251.9), y + 0.1, at(247), y + 0.33, tint("ink", 0.6))
    say(c, (at(251.9) + at(247)) / 2, y + 0.215, "no coal known")
    for t, words in ((251.9, "251.9"), (247, "247"), (242, "242")):
        c.segment((at(t), y - 0.05), (at(t), y + 0.05), color="ink", width=1.0)
        say(c, at(t), y - 0.16, words)
    c.point((at(251.9), y), color="accent", r=3.2)
    say(c, at(251.9) - 0.32, y + 0.52, "the loss", pos="right", color="accent")
    branching_coral(c, at(243.6), y + 0.05, 0.42)
    say(c, at(243.6) + 0.3, y + 0.25, "new corals", pos="right")
    say(c, W / 2, y - 0.42, "million years ago")
