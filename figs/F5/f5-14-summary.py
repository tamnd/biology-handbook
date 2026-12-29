"""F5, Chapter 14, fig:f5-14-summary (summary.md). The chapter in three pictures: the gaps, the width of a valley, and a
spot beside a long band."""

import math

from _f5_14 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 2.0)


def frame(c, x0, x1, y0=0.4, y1=1.5):
    c.segment((x0, y0), (x1 + 0.06, y0), width=0.6, arrow="->")
    c.segment((x0, y0), (x0, y1 + 0.06), width=0.6, arrow="->")


def oval(c, x, y, a, b, turn, **kw):
    pts = [(a * math.cos(t), b * math.sin(t)) for t in (2 * math.pi * k / 72 for k in range(72))]
    c.polygon([(x + p * math.cos(turn) - q * math.sin(turn), y + p * math.sin(turn) + q * math.cos(turn))
               for p, q in pts], **kw)


@figure("f5-14-summary", size=SIZE,
        alt="Three panels: dots, a curve and short bars for the gaps; a valley with a dashed level line and a double"
            " arrow for the range; a round spot and a long narrow band.")
def summary(c):
    sheet(c, *SIZE)
    for x, name in ((0.0, "(a)"), (1.78, "(b)"), (3.56, "(c)")):
        words(c, x, 1.75, name, pos="right")
    frame(c, 0.12, 1.45)

    def curve(q):
        return 0.4 + 1.1 * (q - 0.12) / (0.28 + q - 0.12)

    for q, d in ((0.25, 0.08), (0.42, -0.1), (0.63, 0.09), (0.9, -0.08), (1.2, 0.07)):
        c.segment((q, curve(q)), (q, curve(q) + d), width=1.3)
    c.path([(0.12 + 1.3 * k / 60, curve(0.12 + 1.3 * k / 60)) for k in range(61)], color="accent", width=1.3)
    for q, d in ((0.25, 0.08), (0.42, -0.1), (0.63, 0.09), (0.9, -0.08), (1.2, 0.07)):
        c.point((q, curve(q) + d), r=1.9)
    words(c, 0.78, 0.22, "small gaps")
    frame(c, 1.9, 3.23)
    mid = 2.56
    c.path([(mid + 0.5 * (k / 30 - 1), 0.55 + 0.9 * (k / 30 - 1) ** 2) for k in range(61)], color="accent", width=1.3)
    c.segment((1.9, 0.87), (3.2, 0.87), width=0.7, dash="dashed")
    half = 0.5 * math.sqrt(0.32 / 0.9)
    for q in (mid - half, mid + half):
        c.path([(q, 0.4), (q, 0.87)], color="muted", width=0.8, dash="dotted")
        c.point((q, 0.87), r=1.6)
    c.segment((mid - half, 0.47), (mid + half, 0.47), width=0.9, arrow="<->")
    words(c, mid, 0.22, "the range")
    frame(c, 3.68, 5.02)
    oval(c, 3.98, 1.22, 0.14, 0.12, 0.3, fill=tint("accent", 0.65), color="accent", width=1.0)
    oval(c, 4.5, 0.9, 0.5, 0.07, 0.62, fill=tint("accent", 0.65), color="accent", width=1.0)
    words(c, 4.35, 0.22, "known, or a mix")
