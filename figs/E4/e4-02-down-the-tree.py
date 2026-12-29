"""E4, Chapter 2, fig:e4-02-down-the-tree (02-what-rots-first.md). Why a rotted body is put on the wrong branch. The idea of
stem-ward slippage of sansom2010; the tree is drawn by hand and shows only the order of the branches."""

import numpy as np

from _e4_02 import SKIN, curve, larva, say, w
from bhb.figlib import figure

W, H = w(1), 3.0


def lancelet(c, x, y, s):
    q = lambda p: np.asarray(p, float) * s + np.array([x, y])  # noqa: E731
    c.polygon(q(curve([(0, 0), (0.12, 0.05), (0.4, 0.075), (0.7, 0.065), (0.9, 0.05), (1.0, 0.0), (0.88, -0.05), (0.6, -0.065), (0.3, -0.06), (0.08, -0.035)], closed=True)), fill=SKIN, color="ink", width=0.8)
    c.path(q([(0.01, 0.012), (0.5, 0.025), (0.98, 0.0)]), color="accent", width=2.0)
    for u in np.linspace(0.14, 0.88, 17):
        c.path(q([(u - 0.012, 0.048), (u + 0.01, 0.01), (u - 0.012, -0.03)]), color="ink", width=0.4)


def trout(c, x, y, s):
    q = lambda p: np.asarray(p, float) * s + np.array([x, y])  # noqa: E731
    for f in ([(0.88, 0.03), (1.02, 0.12), (0.98, 0.0), (1.02, -0.11), (0.88, -0.03)], [(0.42, 0.1), (0.48, 0.17), (0.58, 0.09)], [(0.45, -0.1), (0.52, -0.16), (0.57, -0.09)], [(0.7, -0.07), (0.78, -0.13), (0.8, -0.05)]):
        c.polygon(q(f), fill=SKIN, color="ink", width=0.7)
    c.polygon(q(curve([(0, 0), (0.1, 0.065), (0.3, 0.11), (0.55, 0.1), (0.8, 0.045), (0.92, 0.035), (0.92, -0.035), (0.8, -0.05), (0.55, -0.1), (0.3, -0.11), (0.1, -0.065)], closed=True)), fill=SKIN, color="ink", width=0.8)
    c.circle(q([(0.09, 0.025)])[0], 0.016 * s, fill="ink", color=None, n=16)
    c.spline(q([(0.2, 0.07), (0.225, 0.0), (0.195, -0.07)]), color="ink", width=0.6)
    c.path(q([(0.01, -0.012), (0.07, -0.025)]), color="ink", width=0.6)


@figure("e4-02-down-the-tree", size=(W, H), aspect="equal",
        alt="A tree with its root on the left and three tips on the right: a trout above, a larva of "
            "a lamprey in the middle and a lancelet below. Marks on the branches: rod and muscle "
            "blocks on the stem; head, gills and eyes before lamprey and trout; jaws before the "
            "trout. Below, a dashed arrow leads from a rotted lamprey without a head to the lancelet "
            "branch.")
def tree(c):
    c.view(0, W, 0, H)
    a, b, tip = 1.05, 2.45, 3.62
    ya, yb, yc = 1.1, 1.92, 2.72
    m2 = 0.5 * (yb + yc)
    m1 = 0.5 * (ya + m2)
    c.path([(0.12, m1), (a, m1)], width=1.4)
    c.path([(tip, ya), (a, ya), (a, m2), (b, m2)], width=1.4)
    c.path([(tip, yb), (b, yb), (b, yc), (tip, yc)], width=1.4)
    trout(c, 3.72, yc, 1.4)
    larva(c, 3.72, yb, 1.42, width=0.5, muscle=False)
    lancelet(c, 3.72, ya, 1.35)
    say(c, 4.4, yc - 0.3, "trout")
    say(c, 4.4, yb - 0.25, "lamprey larva")
    say(c, 4.4, ya - 0.25, "lancelet")
    for x, y in ((0.55, m1), (1.72, m2), (3.0, yc)):
        c.path([(x, y - 0.07), (x, y + 0.07)], color="ink", width=2.4)
    say(c, 0.05, m1 - 0.2, ["rod, muscle", "blocks"], pos="right")
    say(c, 1.1, m2 + 0.37, ["head, eyes,", "gills in a frame"], pos="right")
    say(c, 3.0, yc - 0.2, "jaws")
    larva(c, 1.25, 0.32, 1.6, head=False, fins=False, belly=False, gills=False, width=0.6)
    say(c, 0.55, 0.40, ["a lamprey,", "rotted"], pos="right")
    c.path([(2.3, 0.45), (2.3, 1.0)], color="accent", width=1.3, dash="dashed", arrow="->")
    say(c, 2.98, 0.40, ["looks as if it", "belonged here"], pos="right")
