"""P1, Chapter 14, fig:p1-14-mustard (section 2). How a bite makes mustard sharp, in the four steps of the mechanism."""

import numpy as np

from _p1_14 import channel, enzyme, hexagon, ion, lead, oil, parent, say, sh, skin, w
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 3.55
X, Y = 1.29, 0.66
JUICE = tint("wall", 0.82)


def cell(c, x0, x1, y0=-0.32, y1=0.50):
    c.rounded_rect(x0, y0, x1, y1, 0.07, fill=JUICE, color="wall", width=2.4)


def whole(c):
    cell(c, -1.02, -0.03)
    cell(c, 0.03, 1.02)
    for x, y, d in ((-0.80, 0.32, 10), (-0.42, 0.33, -25), (-0.76, 0.03, -20), (-0.34, 0.02, 40), (-0.62, -0.18, 15)):
        parent(c, x, y, 0.050, d)
    for x, y, d in ((0.26, 0.29, 200), (0.62, 0.32, 60), (0.36, -0.06, 320), (0.78, 0.02, 150)):
        enzyme(c, x, y, 0.085, d)
    say(c, -0.60, -0.50, "parent substance")
    say(c, 0.56, -0.50, "enzyme")


def torn(c):
    p = [(-1.02, 0.30), (-1.02, -0.32), (1.02, -0.32), (1.02, 0.30), (0.62, 0.34), (0.40, 0.18), (0.16, 0.05), (0.0, -0.02), (-0.16, 0.05), (-0.40, 0.18), (-0.62, 0.34)]
    c.polygon(p, fill=JUICE, color=None)
    c.path([(-0.62, 0.36), (-0.70, 0.31), (-1.02, 0.32), (-1.02, -0.32), (-0.03, -0.32), (-0.03, -0.17), (-0.07, -0.12)], color="wall", width=2.4)
    c.path([(0.62, 0.36), (0.70, 0.31), (1.02, 0.32), (1.02, -0.32), (0.03, -0.32), (0.03, -0.20), (0.08, -0.14)], color="wall", width=2.4)
    tooth = [(-0.40, 0.64), (-0.38, 0.40), (-0.22, 0.16), (0.0, 0.06), (0.22, 0.16), (0.38, 0.40), (0.40, 0.64)]
    c.polygon(np.vstack([sh.spline(tooth, 8)]), fill="white", color="ink", width=1.2)
    say(c, 0.0, 0.42, "tooth")
    for x, y, d in ((-0.84, 0.10, 20), (-0.50, -0.02, -15), (0.20, -0.19, 10), (0.74, 0.08, 40)):
        parent(c, x, y, 0.050, d)
    for x, y, d in ((-0.72, -0.16, 30), (-0.28, -0.16, 180), (0.50, 0.03, 200), (0.80, -0.16, 120)):
        enzyme(c, x, y, 0.085, d)
    say(c, 0.0, -0.50, "the juices mix")


def cut(c):
    parent(c, -1.08, 0.08, 0.085)
    c.arrow((-0.70, 0.08), (-0.46, 0.08), color="ink", width=1.0)
    oil(c, -0.28, 0.08, 0.085)
    c.path([(-0.28, 0.08), (0.10, 0.08)], color="ink", width=1.1)
    hexagon(c, 0.12, 0.08, 0.093)
    oil(c, -0.28, 0.08, 0.085)
    enzyme(c, -0.10, 0.19, 0.20, 270, 20)
    c.arrow((0.34, 0.08), (0.58, 0.08), color="ink", width=1.0)
    hexagon(c, 0.82, 0.30, 0.093)
    oil(c, 0.82, -0.14, 0.085)
    say(c, 0.84, 0.52, "sugar")
    say(c, 0.72, -0.40, "mustard oil")
    say(c, -0.12, 0.54, "enzyme")


def stings(c):
    c.polygon([(-1.24, -0.62), (1.24, -0.62), (1.24, 0.0), (-1.24, 0.0)], fill=tint("signal", 0.88), color=None)
    skin(c, -1.24, 1.24, 0.0, 0.20, gap=(-0.16, 0.16))
    channel(c, 0.0, 0.0, 0.34)
    for x, y in ((0.155, 0.01), (-0.80, 0.34), (-0.52, 0.50), (0.62, 0.30), (0.98, 0.46), (0.36, 0.44)):
        oil(c, x, y, 0.050)
    for x, y in ((-0.10, 0.50), (0.06, 0.36), (0.0, 0.0), (-0.20, 0.34)):
        ion(c, x, y, 0.028)
    c.arrow((0.0, -0.08), (0.0, -0.42), color="ink", width=0.9)
    say(c, -0.70, -0.38, "nerve ending")
    say(c, 0.60, -0.38, "ions flow in")


@figure("p1-14-mustard", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Whole: two neighbouring cells, the left with round dots, each dot joined to a small hexagon, and the right with wedge-shaped enzymes. Torn: the wall between "
            "the cells is broken and dots and wedges mix. Cut: an enzyme parts a dot from its hexagon. Stings: free dots reach a nerve ending with an open channel.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-X, X, -Y, Y)
    whole(a)
    a.caption = "whole"
    torn(b)
    b.caption = "torn"
    cut(d)
    d.caption = "cut"
    stings(e)
    e.caption = "stings"
