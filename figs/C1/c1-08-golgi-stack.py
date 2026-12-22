"""C1, Chapter 8, fig:golgi-stack. The Golgi apparatus as a stack of flat sacs, the cis face toward the endoplasmic
reticulum and the trans face toward the cell edge. A COPII vesicle arrives at the cis face; a vesicle buds from the
trans face toward the granules. Small clocks mark the times along the road. Drawn to scale: one unit is one
nanometre, with a 500 nm bar.

The COPII vesicle is 60 to 80 nm across (verissimo2013); the times are those of boyer2023 (about 30 min to the
Golgi, about 2 h to the granule). A drawing of our own, not a copy of any figure."""

import numpy as np

from bhb.figlib import WIDE, figure, tint

from _c1_08 import CARGO, ER, GOLGI, GRAIN, cargo_dot, clock

CODE = "C1"

COPII_LOW_NM = 60       # a COPII vesicle is 60 to 80 nm across (verissimo2013)
COPII_HIGH_NM = 80
BAR_NM = 500            # the scale bar
GOLGI_MIN = 30          # about 30 min to reach the Golgi (boyer2023)
GRANULE_H = 2           # about 2 h to the granule (boyer2023)


def sac(c, y, half_w):
    """One flat cisterna at height y: a long flattened lens in plum, lumen about 36 nm high."""
    b = 18
    t = np.linspace(0, 2 * np.pi, 80)
    pts = np.stack([half_w * np.cos(t), y + b * np.sin(t)], axis=1)
    c.polygon(pts, fill=tint(GOLGI, 0.6), color=GOLGI, width=0.8)


@figure("c1-08-golgi-stack", size=(WIDE, 2.7),
        alt="A stack of five flat curved sacs. On the lower cis side, small bags arrive from the endoplasmic "
            "reticulum and fuse. A cargo dot moves up through the stack. On the upper trans side, larger bags bud "
            "off, one heading out and one turning aside. Sugar chains on the cargo grow longer from cis to trans.")
def golgi_stack(c):
    assert COPII_LOW_NM == 60 and COPII_HIGH_NM == 80 and BAR_NM == 500
    assert GOLGI_MIN == 30 and GRANULE_H == 2

    ys = [-200 + i * 100 for i in range(5)]
    widths = [360, 350, 340, 330, 320]
    for y, w in zip(ys, widths):
        sac(c, y, w)
    c.label((-370, ys[0]), "cis face", pos="left", color=GOLGI, math=False)
    c.label((330, ys[-1]), "trans face", pos="right", color=GOLGI, math=False)

    # a COPII vesicle arrives at the cis face from the endoplasmic reticulum
    c.circle((-460, -320), 35, fill=tint(GRAIN, 0.6), color=GRAIN, width=0.8)
    cargo_dot(c, (-460, -320), 14)
    c.arrow((-420, -300), (-300, -240), color="ink", width=1.0)
    c.label((-620, -150), "endoplasmic reticulum", pos="left", color=ER, math=False)
    c.label((-460, -390), "COPII vesicle 60 to 80 nm", pos="below", color=GRAIN, math=False)

    # the cargo moves up through the stack, cis to trans
    c.arrow((0, ys[0] + 20), (0, ys[-1] - 20), color=CARGO, width=1.2)

    # a vesicle buds from the trans face toward the granules
    c.circle((430, 300), 55, fill=tint(GRAIN, 0.6), color=GRAIN, width=0.8)
    cargo_dot(c, (430, 300), 24)
    c.arrow((330, 230), (400, 270), color="ink", width=1.0)
    c.label((430, 370), "to the granule", pos="above", color=GRAIN, math=False)

    clock(c, (230, -200), 42, hands=(0.5, 0.25), label="about 30 min")
    clock(c, (430, 120), 42, hands=(0.0, 0.17), label="about 2 h")

    y = -420
    c.segment((-250, y), (-250 + BAR_NM, y), color="ink", width=1.6)
    c.text((-250 + BAR_NM / 2, y), "500 nm", pos="below")
