"""L1, Chapter 14, fig:l1-14-islet-strip. The experiment on small mangrove islands, with made-up numbers of species. Not to scale."""

import math

from _l1_14 import CODE, WATER, mangrove, slab, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
SPOTS = [(-1.35, 1.75), (-0.7, 2.12), (0.0, 2.45), (0.75, 2.2), (-0.92, 1.22), (-0.25, 1.6), (0.55, 1.35), (1.35, 1.55)]


def sign(c, x, y, kind, full):
    """One species: a shape (0 round, 1 square, 2 triangle, 3 diamond, 4 star) and full, empty or pale."""
    r = 0.19
    fill = {1: "ink", 0: "white", 2: tint("ink", 0.6)}[full]
    if kind == 0:
        c.circle((x, y), r, fill=fill, color="ink", width=0.9)
        return
    n, turn = {1: (4, 45), 2: (3, 90), 3: (4, 90), 4: (10, 90)}[kind]
    q = [1.25 * r * (0.45 if kind == 4 and k % 2 else 1.25 if kind == 4 else 1.0) for k in range(n)]
    c.polygon([(x + q[k] * math.cos(math.radians(turn + 360 * k / n)), y + q[k] * math.sin(math.radians(turn + 360 * k / n)))
               for k in range(n)], fill=fill, color="ink", width=0.9)


OLD = [(0, 1), (1, 0), (2, 1), (3, 0), (1, 1), (0, 0), (3, 1), (2, 0)]
NEW = {1: (4, 1), 4: (4, 0), 6: (4, 2)}


def island(c, name):
    c.view(-5.0, 5.0, -0.75, 4.75)
    slab(c, -5.0, 5.0, -0.75, 0, WATER, edge=None)
    c.segment((-5.0, 0), (5.0, 0), color=tint("water", 0.1), width=1.0)
    c.caption = name


def flight(c, p, q):
    c.arrow(p, q, color="accent", width=1.4)


@figure("l1-14-islet-strip", size=(w(1), 3.5), panels=4, cols=2, aspect="equal",
        alt="Four panels with the same small mangrove island in the sea. Panel a, before: eight small signs of "
            "four shapes stand in the crown. Panel b, emptied: a tent covers the island, and there are no signs. "
            "Panel c, first arrivals: three signs in the crown and three arrows that come from the air. Panel d, "
            "some months later: eight signs again, five of shapes that were there before and three of a new "
            "shape, with one arrow in and one arrow out.")
def islet_strip(a, b, c, d):
    island(a, "before")
    mangrove(a, 0, 0, 2.0)
    for (x, y), (kind, full) in zip(SPOTS, OLD):
        sign(a, x, y, kind, full)
    island(b, "emptied")
    mangrove(b, 0, 0, 2.0)
    b.polygon([(-2.6, -0.02), (-2.6, 2.6), (0, 3.9), (2.6, 2.6), (2.6, -0.02)], fill=tint("accent", 0.72), color="ink", width=1.0,
              opacity=0.8)
    for x, top in ((-1.3, 3.25), (0, 3.9), (1.3, 3.25)):
        b.segment((x, 0), (x, top), color="muted", width=0.7)
    b.path([(-2.6, 2.6), (2.6, 2.6)], color="muted", width=0.7)
    island(c, "the first arrivals")
    mangrove(c, 0, 0, 2.0)
    for k in (2, 5, 7):
        sign(c, *SPOTS[k], *OLD[k])
    flight(c, (-4.4, 4.1), (-2.5, 2.9))
    flight(c, (0.6, 4.6), (0.35, 3.1))
    flight(c, (4.4, 3.7), (2.6, 2.5))
    island(d, "some months later")
    mangrove(d, 0, 0, 2.0)
    for k, (x, y) in enumerate(SPOTS):
        sign(d, x, y, *NEW.get(k, OLD[k]))
    flight(d, (-4.4, 4.1), (-2.5, 2.9))
    flight(d, (2.5, 2.7), (4.4, 3.9))
