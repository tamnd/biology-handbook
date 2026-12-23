"""F3, Chapter 4, fig:chapter-map. The five stops of the chapter, left to right: the turning chain, butane and its
energy curve, the chair of glucose, the kink of a cis double bond, and why fat bends."""

import math

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure

XS = [-4.2, -2.1, 0.0, 2.1, 4.2]
LABELS = ["turning\nchain", "butane\ncurve", "chair of\nglucose", "cis\nkink", "why fat\nbends"]


@figure("f3-04-chapter-map", size=(w(0.9), 2.0),
        alt="A path with five stops, left to right, each with a small icon. The turning chain, with two linked"
            " circles. Butane and its energy curve, with a wavy curve that dips and rises. The chair of glucose,"
            " with a folded six-ring. The kink of a cis double bond, with a bent line. Why fat bends, with a drop"
            " and a block.")
def chapter_map(c):
    c.segment((XS[0], 0.0), (XS[-1], 0.0), color="muted", width=0.8)
    for x in XS:
        c.point((x, 0.0), color="ink", r=2.2)

    # 1 turning chain: two linked circles
    c.circle((XS[0] - 0.18, 0.9), 0.18, color="accent", width=1.1)
    c.circle((XS[0] + 0.18, 0.9), 0.18, color="accent", width=1.1)
    # 2 energy curve: a small wave
    xs = [XS[1] - 0.45 + 0.09 * k for k in range(11)]
    c.curve([(x, 0.9 + 0.22 * math.cos((x - XS[1]) * 7)) for x in xs], color="accent", width=1.1)
    # 3 chair: a folded six-ring
    ring = [(-0.4, 0.05), (-0.13, 0.22), (0.13, 0.05), (0.4, -0.1), (0.13, -0.27), (-0.13, -0.1)]
    c.polygon([(XS[2] + dx, 0.9 + dy) for dx, dy in ring], color="accent", width=1.1)
    # 4 cis kink: a bent line
    c.polyline([(XS[3] - 0.4, 0.75), (XS[3], 1.05), (XS[3] + 0.4, 0.75)], color="accent", width=1.2)
    # 5 drop and block
    c.circle((XS[4] - 0.22, 0.9), 0.17, color="accent", width=1.1)
    c.polygon([(XS[4] + 0.05, 0.75), (XS[4] + 0.42, 0.75), (XS[4] + 0.42, 1.08), (XS[4] + 0.05, 1.08)],
              color="accent", width=1.1)

    for x, lab in zip(XS, LABELS):
        top, bottom = lab.split("\n")
        c.text((x, -0.55), top, pos="center", size="footnotesize")
        c.text((x, -0.95), bottom, pos="center", size="footnotesize")
