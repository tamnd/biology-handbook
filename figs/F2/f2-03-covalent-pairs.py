"""F2, Chapter 3, fig:covalent-pairs. Shared pairs drawn as Lewis dots: single, double and triple bonds, and
methane's four bonds."""

import math

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


def shared(c, mid, n, dy=0.13, dx=0.05):
    """n shared pairs stacked at the midpoint of a bond: each pair is two dots."""
    for k in range(n):
        y = mid[1] + (k - (n - 1) / 2) * dy
        c.point((mid[0] - dx, y), r=1.3)
        c.point((mid[0] + dx, y), r=1.3)


def lone(c, centre, angle, r=0.26, dx=0.045):
    """A lone pair just outside an atom, in the given direction (degrees)."""
    bx = centre[0] + r * math.cos(math.radians(angle))
    by = centre[1] + r * math.sin(math.radians(angle))
    off = angle + 90
    ox = 0.045 * math.cos(math.radians(off))
    oy = 0.045 * math.sin(math.radians(off))
    c.point((bx - ox, by - oy), r=1.3)
    c.point((bx + ox, by + oy), r=1.3)


def diatomic(c, cx, letter, n_shared, lones, name, kind):
    left = (cx - 0.5, 0.0)
    right = (cx + 0.5, 0.0)
    c.text(left, letter, pos="center")
    c.text(right, letter, pos="center")
    shared(c, (cx, 0.0), n_shared)
    for a in lones:
        lone(c, left, 180 + a)
        lone(c, right, -a)
    c.text((cx, -0.95), name, pos="center", size="footnotesize", color="mutedtext")
    c.text((cx, -1.25), kind, pos="center", size="footnotesize", color="mutedtext")


@figure("f2-03-covalent-pairs", size=(w(1), 2.9), aspect="auto",
        alt="Four dot drawings in a row. First, two H atoms sharing one pair of dots between them, labelled hydrogen,"
            " single bond. Second, two O atoms sharing two pairs of dots, labelled oxygen, double bond, each oxygen"
            " also carrying two lone pairs. Third, two N atoms sharing three pairs, labelled nitrogen, triple bond,"
            " each nitrogen with one lone pair. Fourth, a carbon atom in the middle sharing one pair with each of four"
            " hydrogen atoms around it, labelled methane, four single bonds.")
def covalent_pairs(c):
    diatomic(c, 0.0, "H", 1, [], "hydrogen", "single bond")
    diatomic(c, 2.1, "O", 2, [60, -60], "oxygen", "double bond")
    diatomic(c, 4.2, "N", 3, [90], "nitrogen", "triple bond")
    # methane
    cx, cy = 6.6, 0.0
    c.text((cx, cy), "C", pos="center")
    hs = [(cx, cy + 0.82), (cx, cy - 0.82), (cx - 0.82, cy), (cx + 0.82, cy)]
    for hx, hy in hs:
        c.text((hx, hy), "H", pos="center")
        mid = ((cx + hx) / 2, (cy + hy) / 2)
        horiz = abs(hx - cx) > abs(hy - cy)
        for k in (-1, 1):
            if horiz:
                c.point((mid[0], mid[1] + 0.05 * k), r=1.3)
            else:
                c.point((mid[0] + 0.05 * k, mid[1]), r=1.3)
    c.text((cx, -0.95), "methane", pos="center", size="footnotesize", color="mutedtext")
    c.text((cx, -1.25), "four single bonds", pos="center", size="footnotesize", color="mutedtext")
