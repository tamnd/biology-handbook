"""M1, Chapter 11, fig:m1-11-summary (summary.md). The chapter in three panels."""

import math

from _m1_11 import Plot, enzyme, head, law, say, sucrose, w
from bhb.figlib import figure

W, H = w(1), 2.75
X = (0.02, 1.76, 3.54, W - 0.02)


@figure("m1-11-summary", size=(W, H), aspect="equal",
        alt="Three panels. First rate: a curve of the product against the time that bends over, with a straight line along its first part. Levelling off: a curve of the "
            "rate against the substrate under a dashed line for the maximum rate, and a dotted line from half of the height down to the Michaelis constant. One enzyme: "
            "above, a full plum enzyme with a round arrow, named turnover number. Below, an empty enzyme and a blue substrate on its way to it, named efficiency.")
def summary(c):
    c.view(0, W, 0, H)
    for a, b, words in zip(X, X[1:], ("First rate", "Levelling off", "One enzyme"), strict=False):
        c.rounded_rect(a, 0.04, b - 0.08 if b < W - 0.1 else b, H - 0.30, 0.08, color="muted", width=0.8, fill="white")
        head(c, (a + b) / 2 - 0.04, H - 0.13, words)
    f = Plot(c, (X[0] + 0.16, 0.44, X[0] + 1.44, 2.02), (0, 1), (0, 1))
    f.frame([], [], 0.08)
    c.path([f(t / 40, 0.92 * (1 - math.exp(-2.6 * t / 40))) for t in range(41)], color="series1", width=1.9)
    c.path([f(0, 0), f(0.42, 0.42 * 0.92 * 2.6)], color="ink", width=1.1, dash="dashed")
    say(c, X[0] + 0.12, 2.26, "product", pos="right", gap=0)
    say(c, X[0] + 0.84, 0.22, "time")
    g = Plot(c, (X[1] + 0.16, 0.44, X[1] + 1.46, 1.90), (0, 6), (0, 1.0))
    g.frame([], [], 0.12)
    c.path([g(0, 1), g(6, 1)], color="muted", width=1.0, dash="dashed")
    g.curve(lambda s: law(s, 1, 1), 0, 6, color="protein", width=2.0)
    c.path([g(0, 0.5), g(1, 0.5), g(1, 0)], color="ink", width=0.9, dash="dotted")
    c.circle(g(1, 0.5), 0.045, fill="ink", color="ink")
    c.label((g(1, 0)[0] + 0.03, 0.56), r"K_\mathrm{M}", pos="right")
    c.label((g(6, 0)[0] - 0.05, 1.78), r"V_\mathrm{max}", pos="left")
    say(c, X[1] + 0.12, 2.26, "rate", pos="right", gap=0)
    say(c, X[1] + 0.84, 0.22, "substrate")
    m = (X[2] + X[3]) / 2
    floor = enzyme(c, m, 1.72, 0.30, 0.19, 0.15)
    sucrose(c, m, floor + 0.09, 0.66)
    for s in (1, -1):
        c.arc((m, 1.72), 0.43, -45 if s == 1 else 135, 45 if s == 1 else 225, color="ink", width=1.4, arrow="->") if hasattr(c, "arc") else None
    say(c, m, 1.24, "turnover number")
    enzyme(c, m - 0.34, 0.68, 0.30, 0.19, 0.15)
    sucrose(c, m + 0.52, 0.94, 0.66)
    c.arrow((m + 0.32, 0.93), (m - 0.10, 0.93), color="ink", width=1.4)
    say(c, m, 0.22, "efficiency")
