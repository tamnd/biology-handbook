"""F3, Chapter 13, fig:aromatic-ring. What makes benzene aromatic: the shared ring and the 4n+2 rule."""

import math

from _f3_13 import CODE, aromatic_ring, double_bond, hexagon, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three parts. On the left, benzene drawn three ways: a Kekule hexagon with three double bonds, a double-"
       "headed resonance arrow, a second Kekule hexagon with the double bonds shifted round, then a hexagon with a"
       " circle inside for the shared ring of electrons. In the middle, a side view of the flat ring with a p"
       " orbital drawn as two lobes above and below each carbon, the lobes joining into one band above the plane"
       " and one below, labelled the shared ring of electrons. On the right, a short checklist: flat ring, every"
       " atom offers a p orbital, and the shared electrons number 4n+2, that is 2, 6 or 10. A caption reads a flat"
       " ring with a full cycle of 4n+2 shared electrons is aromatic and steady.")


def kekule(c, cx, cy, r):
    pts = hexagon(c, cx, cy, r, color="ink", width=0.9)
    for k in (0, 2, 4):
        p, q = pts[k], pts[(k + 1) % 6]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        ix, iy = cx + (mx - cx) * 0.72, cy + (my - cy) * 0.72
        double_bond(c, (p[0] + (ix - mx), p[1] + (iy - my)), (q[0] + (ix - mx), q[1] + (iy - my)),
                    offset=0.0, color="ink", width=0.8)


@figure("f3-13-aromatic-ring", size=(w(1), 3.0), aspect="auto", alt=ALT)
def aromatic_ring_fig(c):
    # left: two Kekule and the circle
    kekule(c, 0.95, 2.2, 0.4)
    c.text((0.95, 1.55), "Kekule", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((1.45, 2.2), (1.9, 2.2), color="ink", width=0.8)
    c.arrow((1.9, 2.2), (1.45, 2.2), color="ink", width=0.8)
    kekule(c, 2.35, 2.2, 0.4)
    c.arrow((2.85, 2.2), (3.3, 2.2), color="muted", width=0.8)
    aromatic_ring(c, 3.75, 2.2, 0.4, color="ink", width=0.9)
    c.text((3.75, 1.55), "one shared ring", pos="center", size="scriptsize", color="accent")

    # middle: side view with p orbitals
    y0 = 0.75
    c.segment((0.6, y0), (3.9, y0), color="ink", width=1.0)
    for x in (0.9, 1.5, 2.1, 2.7, 3.3):
        c.circle((x, y0 + 0.18), 0.1, color="accent", width=0.7, fill="white")
        c.circle((x, y0 - 0.18), 0.1, color="accent", width=0.7, fill="white")
    c.path([(0.75, y0 + 0.3), (2.25, y0 + 0.42), (3.6, y0 + 0.3)], color="accent", width=0.7)
    c.path([(0.75, y0 - 0.3), (2.25, y0 - 0.42), (3.6, y0 - 0.3)], color="accent", width=0.7)
    c.text((2.25, y0 - 0.65), "the shared ring of electrons", pos="center", size="scriptsize", color="accent")

    # right: checklist
    xr = 5.0
    c.text((xr, 2.55), "a ring is aromatic when:", pos="left", size="scriptsize", color="ink")
    c.text((xr, 2.15), "- it is flat", pos="left", size="scriptsize", color="ink")
    c.text((xr, 1.75), "- every atom offers a p orbital", pos="left", size="scriptsize", color="ink")
    c.text((xr, 1.35), "- the shared electrons number", pos="left", size="scriptsize", color="ink")
    c.label((xr + 0.55, 0.98), r"4n+2 = 2,\ 6,\ 10", pos="left", size="scriptsize", color="accent")

    c.text((3.3, 0.18), "a flat ring with a full cycle of 4n+2 shared electrons is aromatic and steady",
           pos="center", size="footnotesize", color="ink")
