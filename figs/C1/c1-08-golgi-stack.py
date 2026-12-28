"""C1, Chapter 8, fig:golgi-stack. The Golgi apparatus as a stack of flat sacs, the cis face toward the endoplasmic
reticulum and the trans face toward the cell edge. A COPII vesicle arrives at the cis face; a vesicle buds from the
trans face toward the granules. Small clocks mark the times along the road. Drawn to scale: one unit is one
nanometre, with a 500 nm bar.

The COPII vesicle is 60 to 80 nm across (verissimo2013); the times are those of boyer2023 (about 30 min to the
Golgi, about 2 h to the granule). A drawing of our own, not a copy of any figure."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import CARGO, ER, FLOW, GOLGI, GRAIN, TAG, cargo_dot, flow_arrow, golgi, lead, ribosomes, sac, vesicle


CODE = "C1"

COPII_LOW_NM = 60       # a COPII vesicle is 60 to 80 nm across (verissimo2013)
COPII_HIGH_NM = 80
BAR_NM = 500            # the scale bar
GOLGI_MIN = 30          # about 30 min to reach the Golgi (boyer2023)
GRANULE_H = 2           # about 2 h to the granule (boyer2023)


@figure("c1-08-golgi-stack", size=(4.25, 2.7),
        alt="A stack of five flat curved sacs. On the lower cis side, small bags arrive from the endoplasmic "
            "reticulum and fuse. A cargo dot moves up through the stack. On the upper trans side, larger bags bud "
            "off, one heading out and one turning aside. Sugar chains on the cargo grow longer from cis to trans.")
def golgi_stack(c):
    inches(c, 4.25, 2.7)
    at = (2.0, 1.32)
    rows = golgi(c, at, 1.7, 1.25, n=5, bow=0.12)
    # The sheet of the endoplasmic reticulum below, with a bud, and the small bags on their way.
    x = np.linspace(0.35, 3.1, 40)
    line = np.stack([x, 0.12 + 0.02 * np.sin(4 * x)], axis=1)
    sac(c, line, 0.13)
    ribosomes(c, line, 0.065 + 0.02, r=0.02, step=0.1, faces=(-1,))
    for p in ((1.28, 0.42), (1.62, 0.5)):
        vesicle(c, p, 0.07)
    flow_arrow(c, [(1.2, 0.24), (1.21, 0.33)], width=0.9)
    c.arrow((1.68, 0.57), (1.74, 0.7), color=FLOW, width=0.9)
    # The cargo moves up; its sugar chain grows from sac to sac.
    for k, row in enumerate(rows):
        y = row[len(row) // 2][1]
        for j in range(k + 1):
            c.segment((1.86 + 0.09 * j, y), (1.95 + 0.09 * j, y), color="ink", width=0.7)
        for j in range(k + 1):
            c.polygon(shape.place(np.array([(-1, 0), (0, 1), (1, 0), (0, -1)]) * 0.034, (1.96 + 0.09 * j, y)), fill=tint(TAG, 0.3),
                      color=TAG, width=0.5)
        cargo_dot(c, (1.83, y), 0.05)
    flow_arrow(c, [(1.55, 0.86), (1.57, 1.4), (1.55, 1.92)], color=CARGO, width=1.3)
    # The larger bags of the trans side: one goes out, one turns aside.
    for p, q in (((2.3, 2.2), (2.7, 2.5)), ((3.05, 2.02), (3.38, 1.92))):
        c.circle(p, 0.14, fill=tint(GRAIN, 0.7), color=GRAIN, width=0.9)
        cargo_dot(c, p, 0.055)
        d = np.subtract(q, p) / np.hypot(*np.subtract(q, p))
        c.arrow(tuple(p + 0.18 * d), tuple(p + 0.42 * d), color=FLOW, width=1.0)
    c.text((1.06, 1.78), "trans side", pos="left", color=GOLGI)
    c.text((1.06, 0.84), "cis side", pos="left", color=GOLGI)
    lead(c, (3.02, 1.35), (2.36, 1.38))
    lines(c, (3.02, 1.35), r"sugar chain\\grows", pos="right", align="left", gap=1.5)
    lead(c, (2.62, 0.5), (1.71, 0.5))
    c.text((2.62, 0.5), "bag of 60 to 80 nm", pos="right", gap=1.5)
    lines(c, (3.18, 0.14), r"endoplasmic\\reticulum", pos="right", align="left", color=ER, gap=1.5)
    c.text((2.66, 2.46), "out", pos="right", gap=1.5)
    c.text((3.52, 1.88), "aside", pos="right", gap=1.5)
