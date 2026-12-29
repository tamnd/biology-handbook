"""L1, Chapter 14, fig:l1-14-summary. The chapter in four pictures. Not to scale."""

from _l1_14 import CODE, CORE, EDGE, GREEN, bird, butterfly, slab, square, w, words  # noqa: F401
from bhb.figlib import figure, tint

BIRDS = [(0.5, 2.3), (1.3, 2.45), (2.2, 2.25), (0.85, 1.75), (1.7, 1.8), (2.45, 1.55), (0.45, 1.15), (1.35, 1.1), (2.1, 0.85), (0.9, 0.45)]


@figure("l1-14-summary", size=(w(1), 3.3), panels=4, cols=2, aspect="equal",
        alt="Four panels. Panel a, time: a large square with ten bird signs and a small square with three. Panel "
            "b, edge and core: a square with a pale rim of the width d and a dark core, with the letters a and d."
            " Panel c, a corridor: two patches joined by a strip with a butterfly on it, and a third patch with "
            "no strip but the same area. Panel d, a road: a pale strip through dark forest with a wider paler "
            "band on each side.")
def summary(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 7, -0.15, 3.15)
    square(a, 0.8, 0.05, 2.9)
    for x, y in BIRDS:
        bird(a, 0.8 + x, 0.05 + y, 0.21)
    square(a, 4.9, 0.05, 1.3)
    for x, y in ((0.35, 0.95), (0.95, 0.65), (0.4, 0.28)):
        bird(a, 4.9 + x, 0.05 + y, 0.21)
    a.caption = "time"
    square(b, 2.4, 0.25, 2.8, 0.7)
    b.path([(2.4, 0.12), (5.2, 0.12)], color="ink", width=0.7, arrow="<->")
    b.label((5.2, 0.12), "a", pos="right", gap=3)
    b.path([(2.4, 1.65), (3.1, 1.65)], color="ink", width=0.7, arrow="<->")
    b.label((2.4, 1.65), "d", pos="left", gap=3)
    b.caption = "edge and core"
    c.polygon([(0.2, 0.95), (1.4, 0.95), (1.4, 1.4), (3.4, 1.4), (3.4, 0.95), (4.6, 0.95), (4.6, 2.15), (3.4, 2.15), (3.4, 1.7), (1.4, 1.7),
               (1.4, 2.15), (0.2, 2.15)], fill=GREEN, color="ink", width=0.8)
    butterfly(c, 2.4, 1.55, 0.42, 90)
    slab(c, 5.35, 6.79, 0.83, 2.27, GREEN, width=0.8)
    c.caption = "a corridor"
    slab(d, 0, 7, 0, 3, CORE, edge="ink", width=0.8)
    slab(d, 0, 7, 0.95, 2.05, EDGE, edge=None)
    slab(d, 0, 7, 1.36, 1.64, tint("ink", 0.6), edge="ink", width=0.6)
    d.caption = "a road"
