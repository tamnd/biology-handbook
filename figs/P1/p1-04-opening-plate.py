"""P1, Chapter 4, fig:p1-04-opening-plate (index.md). A cut hedge of red hibiscus, and one twig with two new shoots from the angles above its leaves."""

import numpy as np

from _p1_04 import GREY, LEAF, PALE, SOFT, STEM, WOOD, blade, lead, leafy, line, oval, rod, w
from bhb.figlib import figure, tint

W, H = w(1), 3.30


def hedge(c, x0, x1, y0, y1):
    rs = np.random.RandomState(4)
    for x in np.linspace(x0 + 0.12, x1 - 0.12, 7):
        rod(c, [(x, y0 - 0.16), (x + 0.02, y0 + 0.30)], 0.05, fill=WOOD, width=0.6)
    c.polygon([(x0, y0 + 0.05), (x0 + 0.03, y1 - 0.02), (x1 - 0.03, y1 - 0.02), (x1, y0 + 0.05)], fill=tint("plastid", 0.30), color=None)
    rows = np.linspace(y0 + 0.04, y1 - 0.05, 11)
    for j, y in enumerate(rows):
        for x in np.linspace(x0, x1, 17) + 0.06 * (j % 2) - 0.03:
            a = rs.uniform(0, 360)
            c.polygon(oval(x + rs.uniform(-0.03, 0.03), y + rs.uniform(-0.02, 0.02), 0.095, 0.052, a, n=16), fill=tint("plastid", rs.choice([0.40, 0.52, 0.64])), color="ink", width=0.35)
    for x in np.linspace(x0 + 0.06, x1 - 0.06, 13):
        k = rs.uniform(0.10, 0.17)
        c.segment((x, y1 - 0.05), (x, y1 + k * 0.6), color="ink", width=0.7)
        for m in (1, -1):
            c.polygon(oval(x + m * 0.045, y1 + k * 0.75, 0.055, 0.024, m * 48, n=16), fill=tint("plastid", 0.70), color="ink", width=0.35)


def shears(c, x, y):
    """Shears that lean on the hedge: two blades up, two handles down."""
    for m in (1, -1):
        c.polygon([(x + m * 0.01, y), (x + m * 0.15, y + 0.72), (x + m * 0.03, y + 0.62)], fill="white", color="ink", width=0.8)
        line(c, (x, y), (x - m * 0.07, y - 0.22), (x - m * 0.17, y - 0.52), color="ink", width=2.6)
        line(c, (x, y), (x - m * 0.07, y - 0.22), (x - m * 0.17, y - 0.52), color=PALE, width=1.3)
    c.circle((x, y), 0.035, fill=GREY, color="ink", width=0.7)


@figure("p1-04-opening-plate", size=(W, H), aspect="equal",
        alt="On the left a hedge of red hibiscus along a lane, cut flat on top, with a pair of garden shears leaning on it. On the right, much larger, one twig of "
            "the hedge. It ends in a straight cut. Below the cut two short new shoots with small leaves stand in the angles between an old leaf and the stem. A thin "
            "line leads from the hedge to the large twig.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, 0.10), (2.72, 0.10), (2.40, 0.48), (0.02, 0.48)], fill=PALE, color=None)
    c.path([(0.02, 0.48), (2.40, 0.48)], color="muted", width=0.9)
    hedge(c, 0.10, 2.20, 0.64, 1.86)
    shears(c, 1.92, 0.70)
    x = 3.86
    rod(c, [(x + 0.02, 0.10), (x - 0.03, 0.9), (x + 0.03, 1.7), (x, 2.56)], 0.20, fill=STEM)
    c.polygon(oval(x, 2.63, 0.10, 0.035), fill=WOOD, color="ink", width=0.9)
    # three old leaves, one at a node, on turns of the stem
    blade(c, (x + 0.09, 1.76), 12, 0.98, 0.72, teeth=6, stalk=0.24, veins=4)
    blade(c, (x - 0.09, 1.26), 172, 1.02, 0.74, teeth=6, stalk=0.24, veins=4)
    blade(c, (x + 0.08, 0.62), -8, 0.98, 0.70, teeth=6, stalk=0.24, veins=4)
    leafy(c, x + 0.10, 1.84, 0.92, 62, pairs=3, teeth=4)
    leafy(c, x - 0.10, 1.34, 0.88, 120, pairs=3, teeth=4)
    c.polygon(oval(x + 0.115, 0.735, 0.06, 0.04, 60), fill=LEAF, color="ink", width=0.7)
    c.circle((1.30, 1.90), 0.16, color="ink", width=0.7)
    lead(c, (1.46, 1.93), (3.70, 2.66))
    _ = SOFT
