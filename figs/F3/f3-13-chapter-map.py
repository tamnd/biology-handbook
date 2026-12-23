"""F3, Chapter 13, fig:chapter-map. The six stops of the chapter."""

from _f3_13 import CODE, aromatic_ring, double_bond, lone_pair, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "Nitrogen joins\nthe skeleton"),
    (3.0, "The\nimine"),
    (5.1, "Vitamin B6 and\ntransamination"),
    (7.1, "A flat ring\nthat is stable"),
    (9.1, "Rings with\nnitrogen"),
    (11.1, "The bases\nof DNA"),
]

ALT = ("A path with six stops, left to right. Nitrogen joins the skeleton, a nitrogen with a lone pair on a chain."
       " The imine, a carbon-to-nitrogen double bond with water leaving. Vitamin B6 and transamination, a ring"
       " passing an amino group from one acid to another. A flat ring that is stable, a hexagon with a circle of"
       " shared electrons. Rings with nitrogen, a ring with one atom marked N. The bases of DNA, two flat rings"
       " paired across a ladder. The last stop is drawn a little larger.")


@figure("f3-13-chapter-map", size=(w(0.95), 2.5), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.3
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 5 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.34), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: a nitrogen with a lone pair on a chain
    c.label((1.0, y + 0.02), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (1.0, y + 0.16), 90, dist=0.08, color="accent")
    c.segment((1.0, y - 0.02), (1.0, y - 0.24), color="ink", width=0.7)
    # stop 2: a C=N with water leaving
    c.label((2.85, y + 0.02), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    double_bond(c, (2.95, y + 0.02), (3.2, y + 0.02), offset=0.03, color="accent", width=0.7)
    c.label((3.3, y + 0.02), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.label((3.0, y - 0.22), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="mutedtext")
    # stop 3: a ring passing a group
    aromatic_ring(c, 5.1, y + 0.04, 0.2, color="ink", width=0.7, circle_frac=0.5)
    c.arrow((4.7, y - 0.24), (5.5, y - 0.24), color="accent", width=0.7)
    # stop 4: a hexagon with a circle
    aromatic_ring(c, 7.1, y + 0.02, 0.24, color="ink", width=0.7)
    # stop 5: a ring with one N
    aromatic_ring(c, 9.1, y + 0.02, 0.24, color="ink", width=0.7)
    c.label((9.1, y + 0.3), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    # stop 6: two flat rings paired across a ladder
    c.path([(10.78, y - 0.26), (10.78, y + 0.3)], color="muted", width=0.9)
    c.path([(11.42, y - 0.26), (11.42, y + 0.3)], color="muted", width=0.9)
    aromatic_ring(c, 10.98, y + 0.04, 0.11, color="ink", width=0.6, circle_frac=0.5)
    aromatic_ring(c, 11.22, y + 0.04, 0.09, color="ink", width=0.6, circle_frac=0.5)
    c.path([(11.08, y + 0.04), (11.14, y + 0.04)], color="muted", width=0.6, dash="dashed")
