"""L1, Chapter 3, fig:l1-03-mangrove-strip (02-how-a-mangrove-drinks.md). The four steps of mech:l1-03-mangrove-water. Drawings, not to scale; salt is shown as dark dots."""

import numpy as np

from _l1_03 import BARK, CODE, LEAF, PALE_LEAF, RIVER, SALT_WATER, leaf, mangrove, oval, rect, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
WALL = tint("membrane", 0.45)


def salt(c, x, y, r=0.022):
    c.circle((x, y), r, fill="ink", color=None)


def drop(c, x, y, s=0.05):
    c.polygon([(x, y + 1.5 * s), (x + 0.75 * s, y + 0.2 * s), (x + 0.7 * s, y - 0.4 * s), (x, y - 0.8 * s), (x - 0.7 * s, y - 0.4 * s), (x - 0.75 * s, y + 0.2 * s)],
              fill="water", color=None)


@figure("l1-03-mangrove-strip", size=(w(1), 1.95), panels=4, cols=4, aspect="equal",
        alt="Four panels. Panel a, the filter: the skin of a root as a wall of cells, with many salt dots outside on the left, small drops that pass through, and one salt dot inside. Panel b, "
            "the pull: a small tree with vapour arrows above its crown, an arrow up the trunk, and arrows of water into its roots under the sea. Panel c, the rest: a leaf in section with two "
            "salt crystals on its upper face above a gland, and salt dots inside a large vacuole of one cell. Panel d, the thrifty leaf: the underside of a leaf with two almost closed pores "
            "and two thin arrows of vapour.")
def strip(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 1.2, 0, 1.5)
    # (a) the wall of the root: two rows of cells
    rect(a, 0.03, 0.08, 0.46, 1.42, fill=SALT_WATER, color=None)
    rect(a, 0.74, 0.08, 1.17, 1.42, fill=RIVER, color=None)
    for i in range(2):
        for k in range(4):
            y = 0.08 + 0.335 * k
            a.rounded_rect(0.46 + 0.14 * i, y + 0.012, 0.60 + 0.14 * i, y + 0.323, 0.03, fill=WALL, color="ink", width=0.6)
    for x, y in ((0.10, 1.32), (0.27, 1.36), (0.40, 1.25), (0.16, 1.14), (0.32, 1.09), (0.09, 0.90), (0.25, 0.90), (0.40, 0.92), (0.14, 0.60), (0.38, 0.58),
                 (0.26, 0.70), (0.09, 0.40), (0.24, 0.40), (0.40, 0.38), (0.15, 0.17), (0.34, 0.18), (0.92, 0.48)):
        salt(a, x, y)
    for y in (0.24, 0.75, 1.17):
        a.arrow((0.42, y), (0.86, y), color="water", width=1.3)
        drop(a, 0.96, y)
    a.caption = "the filter"
    # (b) the tree that pulls
    rect(b, 0.02, 0.08, 1.18, 0.38, fill=SALT_WATER, color=None)
    b.segment((0.02, 0.38), (1.18, 0.38), color="water", width=0.9)
    mangrove(b, 0.6, 0.08, 1.08, width=1.5, leaves=False)
    b.segment((0.02, 0.08), (1.18, 0.08), color="ink", width=0.8)
    for x in (0.36, 0.60, 0.84):
        b.path([(x, 1.20 + 0.05 * (x == 0.60)), (x, 1.46)], color="water", width=1.1, arrow="->")
    b.path([(0.70, 0.46), (0.70, 0.74)], color="water", width=1.3, arrow="->")
    b.path([(0.03, 0.20), (0.20, 0.20)], color="water", width=1.3, arrow="->")
    b.path([(1.17, 0.20), (1.00, 0.20)], color="water", width=1.3, arrow="->")
    b.caption = "the pull"
    # (c) the leaf in section
    rect(c, 0.04, 0.30, 1.16, 1.02, fill=PALE_LEAF, color="ink", width=0.9)
    for k in range(5):
        if k != 1:
            c.rounded_rect(0.05 + 0.222 * k, 0.88, 0.262 + 0.222 * k, 1.01, 0.03, fill=tint("plastid", 0.8), color="ink", width=0.5)
    c.polygon([(0.275, 0.78), (0.482, 0.78), (0.462, 0.90), (0.41, 1.02), (0.347, 1.02), (0.295, 0.90)], fill=WALL, color="ink", width=0.8)
    c.path([(0.378, 0.62), (0.378, 0.98)], color="ink", width=0.8, arrow="->")
    for x, y, s, t in ((0.31, 1.11, 0.075, 10), (0.46, 1.10, 0.062, 35)):
        q = np.radians(np.array([45, 135, 225, 315]) + t)
        c.polygon([(x + s * np.cos(u), y + s * np.sin(u)) for u in q], fill="white", color="ink", width=0.8)
    c.rounded_rect(0.60, 0.36, 1.12, 0.84, 0.07, fill=tint("plastid", 0.65), color="ink", width=0.8)
    c.polygon(oval(0.87, 0.60, 0.20, 0.18), fill=SALT_WATER, color="ink", width=0.7)
    for x, y in ((0.78, 0.66), (0.86, 0.52), (0.95, 0.62), (0.87, 0.70), (0.76, 0.54), (0.97, 0.52), (0.86, 0.61)):
        salt(c, x, y)
    for x, y in ((0.12, 0.42), (0.34, 0.42), (0.12, 0.66)):
        c.rounded_rect(x - 0.05, y - 0.07, x + 0.13, y + 0.11, 0.05, fill=tint("plastid", 0.65), color="ink", width=0.5)
    c.caption = "the rest"
    # (d) the underside of the leaf
    rect(d, 0.04, 0.12, 1.16, 1.02, fill=PALE_LEAF, color="ink", width=0.9)
    for x, y in ((0.36, 0.62), (0.84, 0.42)):
        for s in (-1, 1):
            d.polygon(oval(x + s * 0.055, y, 0.055, 0.17), fill=LEAF, color="ink", width=0.7)
        d.segment((x, y - 0.09), (x, y + 0.09), color="white", width=1.3)
        d.path([(x, y + 0.24), (x + 0.03, y + 0.50), (x, y + 0.80)], color="water", width=0.9, arrow="->")
    d.caption = "the thrifty leaf"
