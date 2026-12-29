"""B1, Chapter 7, fig:b1-07-cloudy (section 4). (a) Light through a tube with cells. (b) Cells at OD 1 against the volume of a cell (Volkmer and Heinemann 2011)."""

import numpy as np

from _b1_07 import GREY, PALE, WATER, Scale, cell, frame, head, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
# volume of one cell (fL), cells in a millilitre at OD 1 (10^8), standard deviation (10^8), for ten ways of growing
ROWS = ((4.4, 7.8, 0.8), (4.0, 5.9, 0.6), (3.2, 11.1, 1.1), (2.3, 19.6, 2.0), (2.4, 16.8, 1.7), (1.9, 19.9, 2.0), (2.1, 21.0, 2.1), (2.1, 23.0, 2.3), (1.5, 21.9, 2.2),
        (1.6, 22.9, 2.3))
TOTAL = 36.0        # 3.6 microlitres in a millilitre, in units of 10^8 fL
RAYS = (1.82, 1.60, 1.38, 1.16, 0.94)
HITS = {1.82: (1.42, 0.62), 1.38: (1.18, -0.78), 0.94: (1.50, -0.50)}       # the ray at this height meets a cell at x and leaves with this slope


@figure("b1-07-cloudy", size=(W, H), aspect="equal",
        alt="Two panels. Panel a: a lamp on the left sends five parallel rays into a tube with rods. Two rays pass between the cells and reach a detector on "
            "the right. Three rays hit cells and leave the tube at an angle, up or down, past the detector. Panel b, a graph: the horizontal axis is the "
            "volume of one cell in femtolitres, from 1 to 5, and the vertical axis the number of cells in a millilitre at an optical density of 1, in units "
            "of one hundred million, from 0 to 30. Ten dots with error bars fall from about 22 at 1.5 femtolitres to about 8 at 4.4. A curve for equal "
            "total volume runs through them.")
def cloudy(c):
    c.view(0, W, 0, H)
    head(c, 0.02, H - 0.10, "(a)", pos="right")
    x0, x1 = 0.96, 1.70
    c.polygon([(x0, 0.52), (x1, 0.52), (x1, 2.05), (x0, 2.05)], fill=WATER, color=None)
    c.path([(x0, 2.22), (x0, 0.52), (x1, 0.52), (x1, 2.22)], color="ink", width=1.3)
    c.polygon([(0.08, 0.80), (0.34, 0.80), (0.34, 1.96), (0.08, 1.96)], fill=PALE, color="ink", width=1.0)
    c.polygon([(2.34, 1.04), (2.46, 1.04), (2.46, 1.72), (2.34, 1.72)], fill="ink", color="ink", width=1.0)
    for y in RAYS:
        if y in HITS:
            x, k = HITS[y]
            c.segment((0.34, y), (x, y), color="accent", width=1.4)
            end = 2.26 if k > 0 else 2.20
            c.arrow((x, y), (end, y + k * (end - x)), color="accent", width=1.0)
        else:
            c.arrow((0.34, y), (2.33, y), color="accent", width=1.4)
    for y, (x, _) in HITS.items():
        cell(c, x, y, 0.26, 0.11, 35, fill=GREY)
    for x, y, a in ((1.12, 1.70, -20), (1.55, 1.27, 60), (1.24, 0.70, 10), (1.10, 1.03, -35), (1.52, 1.49, 5), (1.20, 1.96, 15)):
        cell(c, x, y, 0.22, 0.085, a, fill="white")
    say(c, 0.21, 0.62, "lamp")
    say(c, (x0 + x1) / 2, 0.36, "tube")
    say(c, 2.36, 0.88, "detector")
    # (b) cells at OD 1
    sx, sy = Scale(1, 5, 3.18, 5.18), Scale(0, 30, 0.52, 2.20)
    head(c, 2.80, H - 0.10, "(b)", pos="right")
    say(c, 3.04, H - 0.10, r"$10^8$ cells in 1 mL at OD 1", pos="right")
    vs = np.linspace(TOTAL / 30, 5, 60)
    c.curve([(sx(v), sy(TOTAL / v)) for v in vs], color="accent", width=1.6)
    for v, n, sd in ROWS:
        c.segment((sx(v), sy(n - sd)), (sx(v), sy(n + sd)), color="ink", width=0.9)
        for u in (-sd, sd):
            c.segment((sx(v) - 0.025, sy(n + u)), (sx(v) + 0.025, sy(n + u)), color="ink", width=0.9)
        c.circle((sx(v), sy(n)), 0.032, fill="ink", color="white", width=0.4)
    frame(c, sx, sy, [(v, str(v)) for v in range(1, 6)], [(v, str(v)) for v in (0, 10, 20, 30)])
    say(c, 4.18, 0.16, "volume of one cell, in fL")
    say(c, sx(3.05), sy(24.5), "equal total", pos="right", color="accent")
    say(c, sx(3.05), sy(21.3), "volume", pos="right", color="accent")
    c.path([(sx(3.0), sy(21.8)), (sx(2.62), sy(TOTAL / 2.62) + 0.05)], color="accent", width=0.6)


assert len(ROWS) == 10
