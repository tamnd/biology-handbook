"""F2, Chapter 3, fig:covalent-pairs. Shared pairs drawn as Lewis dots: single, double and triple bonds, and
methane's four bonds."""

import math

from _f2_03 import w
from bhb.figlib import figure

D = 0.62                # inches between two bonded atoms


def shared(c, p, q, n=1):
    """n shared pairs in the middle between the atoms p and q. The two dots of a pair stand across the bond."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ux, uy = (q[0] - p[0]) / math.dist(p, q), (q[1] - p[1]) / math.dist(p, q)
    for k in range(n):
        along = (k - (n - 1) / 2) * 0.09
        for s in (-0.045, 0.045):
            c.point((mx + along * ux - s * uy, my + along * uy + s * ux), r=1.5)


def lone(c, centre, angle, r=0.15):
    """A lone pair outside an atom, in the given direction (degrees)."""
    a = math.radians(angle)
    for s in (-0.045, 0.045):
        c.point((centre[0] + r * math.cos(a) - s * math.sin(a), centre[1] + r * math.sin(a) + s * math.cos(a)), r=1.5)


def diatomic(c, cx, letter, n, lones):
    left, right = (cx - D / 2, 0.0), (cx + D / 2, 0.0)
    c.text(left, letter)
    c.text(right, letter)
    shared(c, left, right, n)
    for a in lones:
        lone(c, left, 180 - a)
        lone(c, right, a)


@figure("f2-03-covalent-pairs", size=(w(1), 2.1),
        alt="Four dot drawings in a row. First, two H atoms sharing one pair of dots between them, labelled hydrogen,"
            " single bond. Second, two O atoms sharing two pairs of dots, labelled oxygen, double bond, each oxygen"
            " also carrying two lone pairs. Third, two N atoms sharing three pairs, labelled nitrogen, triple bond,"
            " each nitrogen with one lone pair. Fourth, a carbon atom in the middle sharing one pair with each of four"
            " hydrogen atoms around it, labelled methane, four single bonds.")
def covalent_pairs(c):
    diatomic(c, 0.0, "H", 1, [])
    diatomic(c, 1.4, "O", 2, [60, -60])
    diatomic(c, 2.8, "N", 3, [0])
    centre = (4.4, 0.0)                      # methane
    c.text(centre, "C")
    for ux, uy in ((0, 1), (0, -1), (-1, 0), (1, 0)):
        h = (centre[0] + 0.52 * ux, 0.52 * uy)
        c.text(h, "H")
        shared(c, centre, h)
    for x, name, kind in ((0.0, "hydrogen", "single bond"), (1.4, "oxygen", "double bond"),
                          (2.8, "nitrogen", "triple bond"), (4.4, "methane", "four single bonds")):
        c.text((x, -0.85), name)
        c.text((x, -1.05), kind, color="muted")
