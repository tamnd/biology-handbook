"""L1, Chapter 3, fig:l1-03-transplant (06-over-the-edge-of-the-map.md). Two edges that look the same on a map. Drawings, not to scale."""

import numpy as np

from _l1_03 import CODE, SOIL, herb, lines, w  # noqa: F401
from bhb.figlib import figure

SAND = "#eadcb4"


@figure("l1-03-transplant", size=(w(1), 2.55), panels=2, cols=2, aspect="equal",
        alt="Two drawings side by side. Drawing a, a limit of conditions: a mountain slope with a dashed line across it. Below the line stand two tall plants with flowers, and above it stands one "
            "small plant without flowers; an arrow shows that it was carried up. The words say carried up, alive, almost no seed. Drawing b, a limit of travel: a row of three dunes with a dashed "
            "line between the second and the third. Plants with flowers stand on the first two dunes, and more of them stand on the third; an arrow shows that they were carried across. The words "
            "say carried over, more than tripled.")
def transplant(a, b):
    for p in (a, b):
        p.view(0, 2.5, 0, 2.1)
    # (a) the slope: from (0, 0.25) up to (2.5, 1.5)

    def slope(x):
        return 0.25 + 0.50 * x + 0.03 * np.sin(4 * x)
    xs = np.linspace(0, 2.5, 60)
    a.polygon([(0, 0), *[(x, slope(x)) for x in xs], (2.5, 0)], fill=SOIL, color="ink", width=0.8)
    a.segment((0.0, 1.18), (2.5, 1.18), color="ink", width=1.0, dash="dashed")
    herb(a, 0.30, slope(0.30), 0.46, flowers=3)
    herb(a, 0.80, slope(0.80), 0.46, flowers=3)
    herb(a, 2.18, slope(2.18), 0.24, flowers=0)
    a.path([(0.98 + 1.04 * t, 1.28 + 0.24 * t + 0.72 * t * (1 - t)) for t in np.linspace(0, 1, 30)], color="ink", width=1.1, arrow="->")
    a.text((1.30, 1.88), "\\strut carried up", pos="center")
    lines(a, 1.80, 0.62, ["alive, almost", "no seed"], pos="center")
    a.caption = "a limit of conditions"

    top = [(x0 + u * (x1 - x0), 0.35 + 0.24 * np.sin(np.pi * u) ** 1.5) for x0, x1 in ((0, 0.76), (0.76, 1.44), (1.70, 2.5)) for u in np.linspace(0, 1, 40)]
    b.polygon([(0, 0), *top, (2.5, 0)], fill=SAND, color="ink", width=0.8)
    b.segment((1.57, 0.02), (1.57, 1.95), color="ink", width=1.0, dash="dashed")
    herb(b, 0.38, 0.57, 0.42)
    herb(b, 1.10, 0.57, 0.42)
    for x, y in ((1.92, 0.50), (2.10, 0.58), (2.28, 0.50)):
        herb(b, x, y, 0.42)
    b.path([(1.12 + 0.92 * t, 1.12 + 1.0 * t * (1 - t)) for t in np.linspace(0, 1, 30)], color="ink", width=1.1, arrow="->")
    b.text((0.85, 1.50), "\\strut carried over", pos="center")
    lines(b, 2.06, 1.72, ["more than", "tripled"], pos="center")
    b.caption = "a limit of travel"
