"""F2, Chapter 6, fig:opening-plate. Two ponds in winter. Left: the real pond, a lid of ice floating on liquid water
near 4 degrees, with fish alive below. Right: an imagined pond in which ice sank, frozen solid with the fish trapped.
A bracket marked "ice floats" joins the two."""

from _f2_06 import CODE, WATER, fish, w
from bhb.figlib import figure, tint

import numpy as np


def basin(x0, y1):
    """The points of a pond of 2.4 inches with its left bank at x0, from the height y1 down and up again."""
    bed = lambda x: 1.35 * (1 - abs(2 * x / 2.4 - 1) ** 3.2) if 0 <= x <= 2.4 else 0
    xs = np.linspace(0, 2.4, 601)
    return [(x0 + x, -bed(x)) for x in xs if -bed(x) <= y1]


def plant(c, x, y, h, color):
    for s in (-1, 0, 1):
        c.spline([(x, y), (x + 0.03 * s, y + 0.35 * h), (x + 0.05 * s - 0.02, y + 0.7 * h),
                  (x + 0.09 * s, y + h * (1 - 0.15 * abs(s)))], color=color, width=1.3, cap="round")


@figure("f2-06-opening-plate", size=(w(1), 2.6),
        alt="Two ponds in winter, side by side. On the left, the real pond: a lid of ice floats on the top, and below"
            " it the water is liquid, with fish and plants alive in the dark. A thermometer in the deep water reads"
            " about 4 degrees Celsius. On the right, an imagined pond in which ice sinks: the pond has frozen solid"
            " from the bottom up, and the fish are trapped in the ice. A bracket joins the two and is marked ice"
            " floats.")
def opening_plate(c):
    for x0, sinks in ((0, False), (2.8, True)):
        ice = tint(WATER, 0.88)
        c.polygon(basin(x0, 0), color=None, fill=ice if sinks else tint(WATER, 0.6))
        if not sinks:
            c.polygon([p for p in basin(x0, 0) if p[1] >= -0.24], color=None, fill=ice)
            low = basin(x0, -0.24)
            c.segment(low[0], low[-1], color=WATER, width=1.0)
        c.segment((x0, 0), (x0 + 2.4, 0), color=WATER, width=1.2)
        c.path([(x0 - 0.1, 0)] + basin(x0, 0) + [(x0 + 2.5, 0)], width=1.2)
        col = "muted" if sinks else "ink"
        for x, y in ((0.55, -0.62), (0.95, -0.98), (1.05, -0.45)):
            fish(c, (x0 + x, y), 0.32, col)
        for x, h in ((0.75, 0.35), (1.75, 0.4)):
            plant(c, x0 + x, -1.3, h, "muted" if sinks else "plastid")
        c.text((x0 + 1.2, -0.12), "solid ice" if sinks else "ice")
        c.text((x0 + 1.2, -1.42), "if ice sank: frozen solid" if sinks else "ice floats: the fish live on", pos="below")
    # the thermometer in the deep water
    x, y = 1.5, -0.75
    c.rounded_rect(x - 0.035, y, x + 0.035, y + 0.42, 0.03, width=0.8, fill="white")
    c.circle((x, y - 0.02), 0.06, width=0.8, fill="accent")
    c.segment((x, y), (x, y + 0.16), color="accent", width=1.6)
    c.label((x + 0.05, y - 0.02), r"\approx 4\,^{\circ}\mathrm{C}", pos="right", gap=1)
    c.brace((1.2, 0.12), (4.0, 0.12), label=r"\text{ice floats}", color="accent")
