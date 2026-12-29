"""A2, Chapter 10, fig:a2-10-capillary-wall (section 6). A capillary cut along its length, with four ways through its wall."""

import numpy as np

from _a2_10 import PLASMA, badge, disc, lead, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
CELL = tint("membrane", 0.62)
TOP, LOW = 1.92, 0.92         # the inner sides of the wall


def flat_cell(c, x0, x1, y, up, core):
    """One cell of the wall: flat, thicker at its nucleus. y is the inner side, up = 1 for the upper wall."""
    m, t, g = core, 0.09, 0.05
    outer = sh.spline(np.array([(x0 + g, y + up * t), (m - 0.62, y + up * t), (m - 0.36, y + up * (t + 0.02)), (m, y + up * 0.24), (m + 0.36, y + up * (t + 0.02)), (m + 0.62, y + up * t), (x1 - g, y + up * t)]), 10)
    c.polygon(np.vstack([outer, [(x1 - g, y), (x0 + g, y)]]), fill=CELL, color="ink", width=0.9)
    c.polygon(sh.place(sh.blob(0.17, 0.055, rough=0, n=32), (m, y + up * 0.125), 0), fill=tint("dna", 0.45), color="dna", width=0.7)


@figure("a2-10-capillary-wall", size=(W, H), aspect="equal",
        alt="A capillary cut along its length, with blood in the middle and tissue above and below. The wall is one layer of flat cells with narrow gaps between them. Four "
            "numbered arrows lead from the blood to the tissue. 1: oxygen goes straight through a cell. 2: glucose and salts go through a gap. 3: a small bag carries a "
            "few large molecules through a cell. 4: water runs out through a gap. A large protein in the blood is stopped at the gap, by a thin fringe on the inner side "
            "of the wall.")
def wall(c):
    c.view(0, W, 0, H)
    c.polygon([(0, LOW - 0.09), (W, LOW - 0.09), (W, TOP + 0.09), (0, TOP + 0.09)], fill=PLASMA, color=None)
    for x in np.arange(0.05, W, 0.075):                       # the fringe
        c.segment((x, TOP - 0.01), (x + 0.012, TOP - 0.11), color="signal", width=0.9)
        c.segment((x, LOW + 0.01), (x + 0.012, LOW + 0.11), color="signal", width=0.9)
    ends = [-0.30, 1.62, 3.52, W + 0.35]
    for k in range(3):
        flat_cell(c, ends[k], ends[k + 1], TOP, 1, (0.30, 2.36, 4.60)[k])
    low = [-0.30, 2.60, W + 0.35]
    for k in range(2):
        flat_cell(c, low[k], low[k + 1], LOW, -1, (0.55, 4.55)[k])
    for x in (0.62, 2.10, 4.72):
        disc(c, x, 1.42, 0.24)
    # 1 oxygen, 2 glucose and salts
    c.arrow((1.06, 1.60), (1.06, 2.32), color="energy", width=1.8)
    badge(c, 1.06, 1.50, 1)
    c.arrow((1.62, 1.60), (1.62, 2.32), color="protein", width=1.8)
    badge(c, 1.62, 1.50, 2)
    # 3 the bag
    c.arrow((3.12, 1.60), (3.12, 2.32), color="ink", width=1.8)
    c.circle((3.12, TOP + 0.05), 0.075, fill="white", color="ink", width=0.9)
    c.circle((3.12, TOP + 0.05), 0.035, fill="signal", color=None)
    badge(c, 3.12, 1.50, 3)
    # 4 water
    c.arrow((3.52, 1.60), (3.52, 2.32), color="water", width=2.4)
    badge(c, 3.52, 1.50, 4)
    # the protein that stays
    c.polygon(sh.place(sh.blob(0.17, 0.12, rough=0.10), (2.60, 1.13), 0.2), fill="signal", color="ink", width=0.8)
    say(c, 1.06, 2.44, "oxygen")
    say(c, 1.72, 2.62, "glucose, salts")
    say(c, 2.82, 2.44, "a bag")
    say(c, 3.70, 2.44, "water")
    say(c, 0.06, 0.54, "tissue", pos="right")
    say(c, 0.06, 2.46, "tissue", pos="right")
    say(c, 4.02, 1.42, "blood")
    lead(c, (1.62, 0.52), (2.50, 1.05))
    say(c, 1.60, 0.46, "protein", pos="left")
    lead(c, (2.92, 0.36), (2.60, 0.86))
    say(c, 2.94, 0.32, "gap", pos="right")
    lead(c, (3.62, 0.52), (3.58, 1.00))
    say(c, 3.66, 0.44, "fringe")
    lead(c, (4.62, 0.52), (4.90, 0.86))
    say(c, 4.52, 0.44, "a cell of the wall")
