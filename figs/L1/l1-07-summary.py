"""L1, Chapter 7, fig:l1-07-summary (summary.md). Three ways in which numbers meet a limit. Curves without a scale."""

import math

from _l1_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

JUMPS = [0.72, 1.16, 1.02, 1.26, 0.86, 1.08, 1.22, 0.74, 0.98, 1.20, 0.82, 1.12, 0.92]


@figure("l1-07-summary", size=(w(1), 1.95), panels=3, cols=3, aspect="auto",
        alt="Three curves of numbers in time. Panel a, a limit: the curve rises like an S and bends to a dashed level. Panel b, a limit"
            " and shaking: a zigzag line jumps around the dashed level and stays within a grey band. Panel c, a limit that comes late: a"
            " wave rises far above the dashed level and falls far below it, again and again.")
def summary(p1, p2, p3):
    for p in (p1, p2, p3):
        p.view(-0.3, 10.4, -0.2, 2.35)
        p.path([(0, 2.15), (0, 0), (10.2, 0)], color="mutedtext", width=0.8, arrow="<->")
        p.text((0.25, 2.15), "number", pos="right", color="mutedtext", size="footnotesize")
        p.text((10.2, 0), "time", pos="below left", gap=3, color="mutedtext", size="footnotesize")
    p2.polygon([(0, 0.68), (10, 0.68), (10, 1.32), (0, 1.32)], fill=tint("muted", 0.72), color=None)
    for p in (p1, p2, p3):
        p.segment((0, 1), (10, 1), color="ink", width=0.8, dash="dashed")
    p1.path([(0.1 * k, 1 / (1 + 24 * math.exp(-0.95 * 0.1 * k))) for k in range(101)], color="accent", width=1.6)
    p2.path([(0.3 + 0.78 * k, v) for k, v in enumerate(JUMPS)], color="accent", width=1.4)
    p3.path([(0.1 * k, math.exp(-0.18 + 0.82 * math.sin(2 * math.pi * (0.1 * k - 0.95) / 3.3))) for k in range(101)], color="accent", width=1.6)
    p1.caption = "a limit"
    p2.caption = "a limit and shaking"
    p3.caption = "a limit that comes late"
