"""A1, Chapter 13, fig:a1-13-rebuild-strip (section 4). A sea squirt larva becomes a bag, in four steps."""

import numpy as np

from _a1_13 import GREY, INNER, PALE, ROD, bag, larva, oval, put, slit, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.55
S = 2.15
WALL = -1.08


def wall(c):
    c.polygon([(-1.26, -0.66), (WALL, -0.66), (WALL, 0.66), (-1.26, 0.66)], fill=GREY, color=None)
    c.segment((WALL, -0.66), (WALL, 0.66), color="ink", width=1.2)


def pair(c, q, ang=0.0):
    c.polygon(q(oval(-0.375, -0.026, 0.078, 0.038)), fill=INNER, color="ink", width=0.6)


@figure("a1-13-rebuild-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four side views with a wall at the left. Panel a: a larva sticks to the wall with its front end. Its tail points to the right and holds a "
            "rod with cross lines and a hollow cord above it. Panel b: the tail is a short stump, and the rod in it is broken in pieces. Panel c: no "
            "tail; the trunk is attached by a short stalk, an arrow shows that the inside turns, and the mouth points away from the wall. One pair of "
            "slits is open. Panel d: a bag with two openings, a throat with rows of slits, a gut and arrows for water going in at one opening and out "
            "at the other.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.27, 1.27, -0.68, 0.68)
        wall(c)
    x = WALL + 0.51 * S
    larva(a, x, 0.0, S, slits=False)
    a.caption = "stuck, 24 to 27 hours"
    # the stump
    q = put(x, 0.0, S)
    stump = sh.spline([(-0.27, 0.075), (-0.16, 0.062), (-0.06, 0.045), (-0.035, 0.0), (-0.06, -0.045), (-0.16, -0.062), (-0.27, -0.075)], 8)
    b.polygon(q(stump), fill=PALE, color="ink", width=0.9)
    larva(b, x, 0.0, S, slits=False, tail=False)
    for u, v, g in ((-0.225, 0.010, 20), (-0.165, 0.028, -35), (-0.175, -0.025, 60), (-0.115, 0.000, 10), (-0.075, 0.015, 80), (-0.105, -0.032, -20)):
        p = q([(u, v)])[0]
        r = lambda z: sh.place(z, p, g, 1.0)
        b.polygon(r([(-0.050, -0.035), (0.050, -0.035), (0.050, 0.035), (-0.050, 0.035)]), fill=ROD, color="ink", width=0.7)
        b.path(r([(0, -0.035), (0, 0.035)]), color="ink", width=0.5)
    b.caption = "the tail goes in, 27 to 29 hours"
    # the turn
    stalk = sh.spline([(WALL, 0.10), (WALL + 0.16, 0.055), (WALL + 0.32, 0.09), (WALL + 0.32, -0.09), (WALL + 0.16, -0.055), (WALL, -0.10)], 8)
    d.polygon(stalk, fill=PALE, color="ink", width=0.9)
    body = sh.spline([(-0.80, 0.0), (-0.70, 0.26), (-0.35, 0.38), (0.05, 0.33), (0.26, 0.17), (0.40, 0.13), (0.41, -0.05), (0.27, -0.08), (0.14, -0.28), (-0.25, -0.38), (-0.65, -0.28)], 8, closed=True)
    d.polygon(body, fill=PALE, color="ink", width=0.9)
    d.polygon(sh.spline([(0.36, 0.055), (0.18, 0.09), (-0.05, 0.19), (-0.32, 0.17), (-0.42, 0.0), (-0.30, -0.17), (-0.02, -0.16), (0.14, -0.03), (0.36, 0.015)], 8, closed=True), fill=INNER, color="ink", width=0.7)
    slit(d, -0.16, 0.0, 0.028, 0.085, 10)
    d.path([(0.405, 0.12), (0.412, -0.04)], color="series2", width=2.2)
    t = np.radians(np.linspace(150, 20, 24))
    arc = np.stack([-0.20 + 0.62 * np.cos(t), -0.02 + 0.54 * np.sin(t)], axis=1)
    d.path(arc[:-2], color="series1", width=1.8)
    d.arrow(arc[-4], arc[-1], color="series1", width=1.8)
    d.caption = "the inside turns, 36 to 45 hours"
    q = bag(e, WALL + 0.02, 0.0, 1.72, angle=-90, flip=False)
    o, i = q([(-0.05, 0.99)])[0], q([(0.22, 0.755)])[0]
    e.arrow((o[0] + 0.42, o[1]), (o[0] + 0.05, o[1]), color="series1", width=1.8)
    e.arrow((i[0] + 0.04, i[1] - 0.05), (i[0] + 0.30, i[1] - 0.22), color="series1", width=1.8)
    e.caption = "a bag that feeds and grows"
