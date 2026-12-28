"""L5, Chapter 6, fig:l5-06-leaf-words (02-the-words-of-a-leaf.md). The words of a leaf. Drawn after the definitions of refs
ncsubotany and the usual words of the keys; no leaf is that of a certain species."""

import numpy as np

from _l5_06 import CODE, GREEN, LEAF, WOOD, Leaf, feather, fern, head, lead, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
A = 42.0                     # the direction of the large leaf


def big(c):
    # the twig, the stalk with its leaf, the bud and the two stipules
    c.polygon(sh.tube(sh.spline([(0.42, 0.10), (0.36, 1.0), (0.42, 1.9)], 12), 0.13), fill=WOOD, color="ink", width=0.9)
    foot = np.array([0.45, 0.72])
    d = np.array([np.cos(np.radians(A)), np.sin(np.radians(A))])
    end = foot + 0.52 * d
    c.path([foot, end], color="ink", width=4.4)
    c.path([foot, end], color=tint(GREEN, 0.6), width=3.0)
    leaf = Leaf(end, A, 1.85, 0.92, at=0.42, blunt=0.55)
    leaf.draw(c, veins=8, arch=0.25, rise=0.14, width=1.1, rib=1.5, vein=0.7)
    c.polygon(sh.place(sh.spline([(-0.06, 0), (-0.07, 0.10), (0, 0.24), (0.07, 0.10), (0.06, 0)], 8, closed=True), (0.485, 0.83), -12), fill=tint("rna", 0.45), color="ink", width=0.9)
    for ang in (-28, 8):
        Leaf(foot + [0.0, -0.05], ang - 20, 0.24, 0.11, at=0.35, blunt=0.6).draw(c, fill=tint(GREEN, 0.7), width=0.8, rib=0.5)
    tip, edge, rib, base = leaf.spot(1.0), leaf.spot(0.55, -1.0), leaf.spot(0.72), leaf.spot(0.03, -0.7)
    def name(x, y, words, start, end, pos="right"):
        say(c, x, y, words, pos=pos)
        lead(c, start, end)
        c.circle(tuple(end), 0.018, color=None, fill="ink", n=12)

    name(2.06, 3.02, "tip", (2.16, 2.93), tip + [-0.01, -0.02], pos="center")
    name(1.00, 3.30, "midrib", (1.36, 3.20), rib)
    name(0.52, 2.98, "blade", (0.90, 2.90), leaf.spot(0.60, 0.42) + [-0.10, -0.03])
    name(0.06, 2.66, "side vein", (0.62, 2.57), leaf.spot(0.36, 0.60))
    name(0.46, 2.18, "bud", (0.55, 2.08), np.array([0.51, 0.97]))
    name(2.02, 1.26, "edge", (2.10, 1.35), edge)
    name(1.70, 1.02, "base", (1.68, 1.04), base)
    name(1.22, 0.76, "stalk", (1.20, 0.78), foot + 0.27 * d)
    name(0.92, 0.46, "stipule", (0.90, 0.48), np.array([0.62, 0.59]))
    return leaf


def twig(c, x, y, kind):
    c.path([(x, y - 0.23), (x, y + 0.22)], color=tint("membrane", 0.2), width=2.2)
    for k, h in enumerate((-0.13, 0.02, 0.17)):
        sides = {"alternate": ((20,), (160,))[k % 2], "opposite": (20, 160), "whorled": (12, 168, 55, 125)}[kind]
        for a in sides:
            n = 0.21 if kind != "whorled" or a in (12, 168) else 0.17
            Leaf((x, y + h), a, n, 0.085, blunt=0.5).draw(c, width=0.6, rib=0.4)


def simple(c, x, y):
    c.path([(x, y - 0.24), (x, y - 0.14)], color="ink", width=1.0)
    Leaf((x, y - 0.15), 90, 0.40, 0.24, blunt=0.55).draw(c, veins=4, arch=0.2, width=0.7)


def pinnate(c, x, y):
    feather(c, (x, y - 0.24), 90, 0.36, 3, 0.18, 0.085, end=True, start=0.25, lean=62, blunt=0.5)


def hand(c, x, y):
    c.path([(x, y - 0.24), (x, y - 0.07)], color="ink", width=1.0)
    for a, n in ((90, 0.30), (52, 0.27), (128, 0.27), (12, 0.21), (168, 0.21)):
        Leaf((x, y - 0.07), a, n, 0.10, at=0.62, blunt=0.5).draw(c, width=0.6, rib=0.4)


def twice(c, x, y):
    fern(c, (x, y - 0.24), 90, 0.44, 5, 0.29, 8, 0.032, 1.1, start=0.22)


def whole(c, x, y):
    Leaf((x, y - 0.21), 90, 0.42, 0.25, blunt=0.55).draw(c, width=0.8)


def toothed(c, x, y):
    Leaf((x, y - 0.21), 90, 0.42, 0.27, blunt=0.55).draw(c, width=0.7, teeth=9, depth=0.24)


def lobed(c, x, y):
    Leaf((x, y - 0.21), 90, 0.43, 0.34, blunt=0.42).draw(c, width=0.7, lobes=3, depth=0.55)


def v_feather(c, x, y):
    Leaf((x, y - 0.21), 90, 0.42, 0.26, blunt=0.55).draw(c, veins=5, arch=0.2, width=0.7, vein=0.6)


def v_hand(c, x, y):
    f = Leaf((x, y - 0.20), 90, 0.41, 0.36, at=0.36, blunt=0.5)
    f.draw(c, width=0.7)
    for s in (-1, 1):
        for row in (((0, 0), (0.2, 0.36), (0.45, 0.52), (0.76, 0.55)), ((0, 0), (0.1, 0.55), (0.25, 0.76), (0.45, 0.84))):
            c.path(sh.spline([f.spot(t, s * k) for t, k in row], 8), color="ink", width=0.6)


def v_grass(c, x, y):
    f = Leaf((x, y - 0.22), 90, 0.45, 0.13, at=0.4, blunt=0.35)
    f.draw(c, width=0.7)
    for s in (-0.66, -0.33, 0.33, 0.66):
        c.path(f.spot(np.linspace(0.03, 0.94, 14), s), color="ink", width=0.45)


ROWS = [("On the twig", [(2.92, lambda c, x, y: twig(c, x, y, "alternate"), "alternate"), (3.80, lambda c, x, y: twig(c, x, y, "opposite"), "opposite"),
                         (4.72, lambda c, x, y: twig(c, x, y, "whorled"), "whorled")]),
        ("Blade", [(2.80, simple, "simple"), (3.40, pinnate, "feather"), (4.00, hand, "hand"), (4.76, twice, "twice feather")]),
        ("Edge", [(2.92, whole, "entire"), (3.80, toothed, "toothed"), (4.72, lobed, "lobed")]),
        ("Veins", [(2.92, v_feather, "feather"), (3.80, v_hand, "hand"), (4.72, v_grass, "parallel")])]


@figure("l5-06-leaf-words", size=(W, H), aspect="equal",
        alt="Left: a large leaf on a piece of twig, with nine names: tip, edge, side vein, midrib, blade, base, stalk, bud, stipule. The bud sits in the"
            " angle between stalk and twig. Right: four rows of small drawings. On the twig: alternate, opposite, whorled. Blade: simple, feather, hand,"
            " twice feather. Edge: entire, toothed, lobed. Veins: feather, hand, parallel.")
def plate(c):
    c.view(0, W, 0, H)
    big(c)
    c.segment((2.50, 0.05), (2.50, H - 0.05), color="muted", width=0.6)
    for k, (name, cells) in enumerate(ROWS):
        y = H - 0.885 * k
        head(c, 2.58, y - 0.10, name, pos="right", color="accent")
        for x, f, word in cells:
            f(c, x, y - 0.44)
            say(c, x, y - 0.775, word)
