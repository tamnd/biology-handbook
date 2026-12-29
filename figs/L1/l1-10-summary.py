"""L1, Chapter 10, fig:l1-10-summary (summary.md). The chapter on one page: the sign, the loads, the late brake, the turn."""

import math

import numpy as np

from _l1_10 import CODE, buffalo, egret, lines, say, tit, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55


@figure("l1-10-summary", size=(W, H), aspect="equal",
        alt="Four fields. The sign: a buffalo with an egret, a minus, and the same buffalo without it. How many: ten small birds, eight with no tick or one and two with many; few hosts carry most. A late brake: a wave of"
            " birds and behind it a dashed wave of worms; the load peaks after the birds. The sign can turn: a line from harm to help with an arrow each way; soil, heat, enemies, age.")
def summary(c):
    c.view(0, W, 0, H)
    m, h = 2.62, 1.78
    c.segment((m, 0.06), (m, H - 0.06), color="muted", width=0.8)
    c.segment((0.04, h), (W - 0.04, h), color="muted", width=0.8)
    for x, y, t in ((0.05, H - 0.14, "How to find the sign"), (m + 0.13, H - 0.14, "How many"), (0.05, h - 0.17, "A late brake"), (m + 0.13, h - 0.17, "The sign can turn")):
        say(c, x, y, "\\textbf{" + t + "}", pos="right")
    # the sign
    for x, bird in ((0.50, True), (1.98, False)):
        c.segment((x - 0.45, 2.42), (x + (0.80 if bird else 0.54), 2.42), color="ink", width=0.8)
        buffalo(c, x, 2.42, 0.76, width=0.7)
        if bird:
            egret(c, x + 0.62, 2.42, 0.24, width=0.6)
    c.segment((1.38, 2.70), (1.51, 2.70), color="ink", width=2.0)
    lines(c, 1.30, 2.18, ["the host with the partner", "less the host without it"])
    # the loads
    for k, n in enumerate((0, 1, 0, 0, 7, 0, 1, 0, 9, 0)):
        tit(c, m + 0.36 + 0.50 * (k % 5), 2.94 - 0.42 * (k // 5), 0.40, ticks=n, width=0.6, seed=3 + k)
    say(c, m + 1.36, 2.08, "few hosts carry most")
    # the brake
    c.path([(0.12, 1.36), (0.12, 0.50), (2.50, 0.50)], color="ink", width=0.9)
    x = np.linspace(0.12, 2.44, 90)
    c.path(np.stack([x, 0.90 + 0.27 * np.sin((x - 0.12) / 1.16 * 2 * math.pi)], axis=1), color="ink", width=1.5)
    c.path(np.stack([x, 0.90 + 0.27 * np.sin((x - 0.12) / 1.16 * 2 * math.pi - 1.4)], axis=1), color="accent", width=1.5, dash="dashed")
    say(c, 0.56, 1.33, "birds")
    say(c, 0.98, 1.33, "worms", color="accent")
    lines(c, 1.30, 0.32, ["the load peaks", "after the birds"])
    # the turn
    y = 1.02
    c.path([(m + 0.14, y), (W - 0.06, y)], color="ink", width=1.2, arrow="<->")
    mid = (m + 0.08 + W) / 2
    c.segment((mid, y - 0.07), (mid, y + 0.07), color="ink", width=1.0)
    say(c, m + 0.14, y - 0.19, "harm", pos="right")
    say(c, mid, y - 0.19, "0")
    say(c, W - 0.06, y - 0.19, "help", pos="left")
    c.path([(mid + 0.80, y + 0.24), (mid - 0.70, y + 0.24)], color="accent", width=1.8, arrow="->")
    c.path([(mid - 0.80, y + 0.12), (mid + 0.70, y + 0.12)], color="accent", width=1.8, arrow="->")
    say(c, mid, 0.42, "soil, heat, enemies, age")
