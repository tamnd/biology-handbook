"""E1, Chapter 9, fig:e1-09-pipefish-mates (07-roles-turned-round.md). Young against mates in the broad-nosed pipefish, where
males were scarce or equal in number. Data: Jones and others 2000."""

import math

from _e1_09 import CODE, PALE, WARM, frame, sheet, w, words  # noqa: F401
from bhb.figlib import figure

MALES = [0, 52.3, 45.4, 54.9, 54.7]
FEMALES = [0, 24.4, 60.4, 42.7]


def pipefish(c, x, y, s, pouch):
    """A pipefish that looks to the left, s long, round (x, y). With a pouch it carries eggs."""

    def mid(u):
        return y + 0.035 * s * math.sin(5.2 * u)

    def half(u):
        if u < 0.22:
            return s * (0.012 + 0.0277 * (max(0.0, u - 0.1) / 0.12) ** 1.5)
        return s * 0.036 * (1 - ((u - 0.16) / 0.84) ** 2.2) + 0.004 * s

    us = [i / 50 for i in range(51)]
    if pouch:
        ps = [0.42 + 0.3 * i / 20 for i in range(21)]
        low = [(x + s * (u - 0.5), mid(u) - half(u) - 0.032 * s * math.sin(math.pi * (u - 0.42) / 0.3) ** 0.5) for u in ps]
        c.polygon([(x + s * (u - 0.5), mid(u)) for u in ps] + low[::-1], fill=WARM, color="ink", width=0.7)
    c.polygon([(x + s * (u - 0.5), mid(u) + half(u)) for u in us] + [(x + s * (u - 0.5), mid(u) - half(u)) for u in us[::-1]],
              fill=PALE, color="ink", width=0.8)
    if pouch:
        for i in range(8):
            u = 0.45 + 0.24 * i / 7
            c.circle((x + s * (u - 0.5), mid(u) - half(u) - 0.012 * s), 0.013 * s, color="ink", fill="white", width=0.5)
    c.circle((x + s * (0.19 - 0.5), mid(0.19) + 0.008 * s), 0.011 * s, color=None, fill="ink")
    c.polygon([(x + s * (u - 0.5), mid(u) + half(u) + d) for u, d in ((0.45, 0), (0.48, 0.04 * s), (0.56, 0.04 * s), (0.6, 0))], fill="white",
              color="ink", width=0.6)
    c.polygon([(x + 0.49 * s, mid(1)), (x + 0.54 * s, mid(1) + 0.035 * s), (x + 0.55 * s, mid(1)), (x + 0.54 * s, mid(1) - 0.035 * s)],
              fill="white", color="ink", width=0.6)


@figure("e1-09-pipefish-mates", size=(w(1), 8.0 / 2.54), aspect="equal",
        alt="A graph of the mean number of young against the number of mates, 0 to 4. Open dots for females: 0, 24, 60 and 43"
            " near a dashed line that climbs steeply. Filled dots for males: 0, then 52, 45, 55 and 55 near a solid line that"
            " climbs less steeply. On the right a female pipefish and a male with eggs in a pouch.")
def mates(c):
    sheet(c, 13.4, 8.0)
    f = frame(c, (0, 4.3), (0, 80), (1.0, 1.25, 8.2, 6.8), [0, 1, 2, 3, 4], [0, 20, 40, 60, 80], "number of mates", "number of young")
    c.segment(f(0, 1.4), f(3.2, 1.4 + 24.1 * 3.2), color="ink", width=1.4, dash="dashed")
    c.segment(f(0, 19.6), f(4.2, 19.6 + 12.1 * 4.2), color="accent", width=1.7)
    for i, v in enumerate(MALES):
        c.point(f(i, v), r=2.9, color="accent")
    for i, v in enumerate(FEMALES):
        c.point(f(i, v), r=2.9, color="ink", hollow=True)
    c.segment((8.8, 6.1), (9.7, 6.1), color="ink", width=1.4, dash="dashed")
    c.point((9.25, 6.1), r=2.9, color="ink", hollow=True)
    words(c, 9.9, 6.1, "females", pos="right")
    pipefish(c, 10.95, 5.2, 4.0, False)
    c.segment((8.8, 3.6), (9.7, 3.6), color="accent", width=1.7)
    c.point((9.25, 3.6), r=2.9, color="accent")
    words(c, 9.9, 3.6, "males", pos="right")
    pipefish(c, 10.95, 2.7, 4.0, True)
    words(c, 11.0, 1.95, "eggs in the pouch")
