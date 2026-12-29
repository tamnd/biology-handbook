"""L1, Chapter 10, fig:l1-10-acacia-strip (section 7). A thorn tree with its guards, a fence, another ant, and beetles."""

import numpy as np

from _l1_10 import BROWN, CODE, ant, elephant, fence, rect, sh, thorn_tree, thorn_twig, tint, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4
NAMES = ["guarded and fed", "a fence", "another ant", "beetles"]


def tunnels(c):
    """The trunk cut open, with the tunnels of beetle larvae."""
    rect(c, 0.10, 0.10, 1.14, 0.62, fill=tint("membrane", 0.72), color="ink", width=0.8)
    for y in (0.10, 0.62):
        rect(c, 0.10, y - 0.035, 1.14, y + 0.035, fill=BROWN, color="ink", width=0.7)
    for pts in ([(0.16, 0.50), (0.36, 0.42), (0.52, 0.50), (0.70, 0.46)], [(0.46, 0.20), (0.62, 0.30), (0.82, 0.24), (1.00, 0.30)], [(0.80, 0.56), (0.92, 0.46), (1.08, 0.50)],
                [(0.16, 0.24), (0.26, 0.30), (0.36, 0.22)]):
        q = sh.spline(np.array(pts), n=8)
        c.polygon(sh.tube(q, np.full(len(q), 0.062)), fill="white", color="ink", width=0.6)
        c.polygon(sh.tube(q[-8:], np.linspace(0.02, 0.05, 8)), fill="accent", color="ink", width=0.5)


@figure("l1-10-acacia-strip", size=(w(1), 2.45), panels=PANELS, cols=PANELS, aspect="equal",
        alt="Four pictures with a thorn tree above and its twig below. a: an elephant reaches for the tree; the twig has three hollow thorns, drops of nectar and five filled ants. b: a fence between them; one hollow"
            " thorn, one drop and two filled ants. c: two open ants on the twig. d: the bare tree, and the trunk cut open with tunnels of beetles.")
def strip(*panels):
    for k, c in enumerate(panels):
        c.view(0, 1.24, 0, 1.82)
        rect(c, 0.02, 0.86, 1.22, 1.80, fill="white", color="muted", width=0.6)
        rect(c, 0.02, 0.02, 1.22, 0.76, fill="white", color="muted", width=0.6)
        c.segment((0.02, 0.95), (1.22, 0.95), color="ink", width=0.8)
        thorn_tree(c, 0.89, 0.95, 0.60, bare=(k == 3), width=0.7)
        if k == 0:
            elephant(c, 0.33, 0.95, 0.60, width=0.6, reach=True)
        else:
            elephant(c, 0.215, 0.95, 0.40, width=0.5)
            fence(c, 0.45, 0.73, 0.95, 0.34)
        if k == 3:
            tunnels(c)
        else:
            y = 0.24
            thorn_twig(c, 0.62, y, 1.06, bulbs=(3, 1, 1)[k], drops=(3, 1, 0)[k], width=0.7)
            spots = {0: [(0.115, 0.29, 0, False), (0.455, 0.325, 0, False), (0.79, 0.325, 0, True), (0.45, 0.66, 0, False), (1.12, 0.31, 0, True)], 1: [(0.455, 0.335, 0, False), (0.98, 0.33, 0, True)],
                     2: [(0.47, 0.335, 0, True), (1.02, 0.33, 0, False)]}[k]
            for x, yy, an, m in spots:
                ant(c, x, yy, 0.155, guard=(k < 2), angle=an, mirror=m, width=0.5)
        c.caption = NAMES[k]
