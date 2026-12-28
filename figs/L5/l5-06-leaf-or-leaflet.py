"""L5, Chapter 6, fig:l5-06-leaf-or-leaflet (03-leaf-or-leaflet.md). Four steps from one blade to the bud. The bud rule is that of
refs ncsubotany; the leaf with seven blades is a drawing of no certain species."""

import numpy as np

from _l5_06 import CODE, GREEN, LEAF, WOOD, Leaf, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.5
A = 14.0                                                 # the direction of the stalk
D = np.array([np.cos(np.radians(A)), np.sin(np.radians(A))])
FOOT = np.array([0.365, 0.62])                            # where the stalk meets the twig, in a panel
AXIS = 1.30
PAIRS = (0.62, 0.86, 1.10)
CHOSEN = (1, 1)                                          # the second pair, the upper blade


def twig(c, o, zoom=1.0, at=(0.0, 0.0)):
    pts = np.array([(0.33, 0.12), (0.31, 0.6), (0.35, 1.2), (0.33, 1.42)])
    c.polygon(sh.tube(sh.spline(list(pts), 10), 0.10) + o, fill=WOOD, color="ink", width=0.8)


def bud(c, p, s=1.0):
    c.polygon(sh.place(sh.spline([(-0.045, 0), (-0.05, 0.06), (0, 0.17), (0.05, 0.06), (0.045, 0)], 8, closed=True), p, -14, s), fill=tint("rna", 0.45), color="ink", width=0.9)


def leaf(c, o, colour):
    """The whole leaf; colour(k, side) says which blades are coloured, and the end blade is k = 3."""
    c.path([FOOT + o, FOOT + AXIS * D + o], color="ink", width=1.6)
    for k, t in enumerate(PAIRS):
        for s in (1, -1):
            Leaf(FOOT + t * D + o, A + 62 * s, 0.42, 0.19, blunt=0.55).draw(c, fill=colour(k, s), width=0.8, veins=0)
    Leaf(FOOT + AXIS * D + o, A, 0.44, 0.20, blunt=0.55).draw(c, fill=colour(3, 1), width=0.8, veins=0)


def lens(c, x, y, r, spot):
    """A round window at (x, y) with two lines to the small ring at `spot`."""
    c.circle(spot, 0.075, color="accent", fill=None, width=1.1, n=40)
    d = np.array([x, y]) - spot
    d = d / np.hypot(*d)
    c.path([spot + 0.075 * d, np.array([x, y]) - r * d], color="accent", width=0.9)
    c.circle((x, y), r, color="accent", fill="white", width=1.3, n=70)


OFF, ON = "white", LEAF


@figure("l5-06-leaf-or-leaflet", size=(W, H), aspect="equal",
        alt="Four panels with the same piece of twig and one stalk with seven blades, three on each side and one at the end. Panel a: one blade is coloured."
            " Panel b: a lens over the foot of this blade shows an empty angle. Panel c: an arrow runs along the stalk towards the twig. Panel d: a lens over"
            " the joint of stalk and twig shows a bud, and all seven blades are coloured as one leaf.")
def plate(c):
    c.view(0, W, 0, H)
    names = ("(a)~choose one blade", "(b)~look at its foot", "(c)~go on down the stalk", "(d)~a bud!")
    one = lambda k, s: ON if (k, s) == CHOSEN else OFF           # noqa: E731
    for i in range(4):
        o = np.array([2.68 * (i % 2), 1.78 if i < 2 else 0.0])
        c.rounded_rect(o[0] + 0.02, o[1] + 0.03, o[0] + 2.59, o[1] + 1.70, 0.05, color="muted", fill=None, width=0.6)
        twig(c, o)
        if i != 3:
            leaf(c, o, one)
        else:
            leaf(c, o, lambda k, s: ON)
            bud(c, FOOT + o + [0.005, 0.05], 0.75)
        say(c, o[0] + 0.62, o[1] + 1.57, names[i], pos="right")
        joint = FOOT + PAIRS[1] * D + o
        if i == 1:
            x, y, r = o[0] + 2.17, o[1] + 0.42, 0.36
            lens(c, x, y, r, joint)
            z = np.array([x - 0.05, y - 0.08])
            c.path([z - 0.27 * D, z + 0.37 * D], color="ink", width=3.0)
            u = np.radians(A + 62)
            c.path([z, z + 0.13 * np.array([np.cos(u), np.sin(u)])], color="ink", width=2.2)
            f = Leaf(z + 0.11 * np.array([np.cos(u), np.sin(u)]), A + 62, 0.62, 0.26, blunt=0.5)
            e = f.edge(n=60)
            e = e[np.hypot(*(e - [x, y]).T) < r - 0.015]
            c.polygon(e, fill=ON, color=None)
            m = f.spot(np.linspace(0, 1, 40))
            for line in (f.spot(np.linspace(0, 1, 60), 1), f.spot(np.linspace(0, 1, 60), -1), m):
                line = line[np.hypot(*(line - [x, y]).T) < r - 0.01]
                c.path(line, color="ink", width=1.0)
        if i == 2:
            a = FOOT + 0.52 * D + o + np.array([0.03, -0.115])
            b = FOOT + 0.12 * D + o + np.array([0.03, -0.115])
            c.path([a, b], color="accent", width=2.0, arrow="->")
            c.circle(FOOT + o + [0.02, 0.0], 0.075, color="accent", fill=None, width=1.1, n=40)
        if i == 3:
            x, y, r = o[0] + 2.17, o[1] + 0.42, 0.36
            c.circle(FOOT + o + [0.02, 0.05], 0.10, color="accent", fill=None, width=1.1, n=40)
            c.path([FOOT + o + [0.07, -0.037], (x - 0.325, y - 0.155)], color="accent", width=0.9)
            c.circle((x, y), r, color="accent", fill="white", width=1.3, n=70)
            c.polygon([(x - 0.21, y - 0.29), (x - 0.03, y - 0.355), (x - 0.03, y + 0.355), (x - 0.21, y + 0.29)], fill=WOOD, color=None)
            c.segment((x - 0.21, y - 0.29), (x - 0.21, y + 0.29), color="ink", width=1.1)
            c.segment((x - 0.03, y - 0.355), (x - 0.03, y + 0.355), color="ink", width=1.1)
            c.path([(x - 0.03, y - 0.13), (x + 0.31, y - 0.05)], color="ink", width=5.0)
            c.path([(x - 0.03, y - 0.13), (x + 0.315, y - 0.049)], color=tint(GREEN, 0.6), width=3.4)
            bud(c, (x + 0.03, y - 0.07), 1.55)
