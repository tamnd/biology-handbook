"""L1, Chapter 16, fig:l1-16-phosphorus-path. The path of phosphorus from rock to the sea bed and back up. Not to scale."""

from _l1_16 import CODE, GREEN, MUD, ROCK, SEA, SOIL, WATER, bend, flow, grass, oval, tree, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-16-phosphorus-path", size=(w(1), 3.2), aspect="equal",
        alt="A long cut from a mountain on the left to the sea on the right. Grey rock crumbles, and an arrow leads down into the"
            " soil of a valley. A ring of two arrows turns between plants and soil. A river leads to the sea, where a second ring"
            " turns between algae and water. An arrow sinks to the mud. A dashed arrow leads under the land back up to the"
            " mountain.")
def phosphorus_path(c):
    c.view(0, 10.58, 0, 6.4)
    face = [(0, 5.0), (0.5, 5.75), (0.95, 5.5), (1.3, 5.75), (1.75, 5.0), (2.05, 4.75), (2.5, 3.9), (2.9, 3.35)]
    land = [(2.9, 3.35), (4.0, 3.15), (5.9, 3.0), (6.4, 2.85), (7.0, 2.35), (7.7, 1.75), (8.6, 1.45), (10.58, 1.35)]
    c.polygon([(7.0, 2.85), (10.58, 2.85), (10.58, 1.3), (7.0, 1.3)], fill=SEA, color=None)
    c.polygon([(0, 0), *face, *land, (10.58, 0)], fill=ROCK, color="ink", width=0.9)
    # the soil of the valley and the mud of the sea
    c.polygon([(2.55, 3.80), (2.9, 3.35), (4.0, 3.15), (5.9, 3.0), (6.4, 2.85), (6.2, 2.35), (4.5, 2.45), (3.0, 2.75)], fill=SOIL, color="ink",
              width=0.7)
    c.polygon([(7.35, 2.05), (7.7, 1.75), (8.6, 1.45), (10.58, 1.35), (10.58, 0.95), (8.5, 1.05), (7.5, 1.5)], fill=MUD, color="ink", width=0.7)
    c.polygon([(5.6, 3.04), (5.9, 3.0), (6.4, 2.85), (7.0, 2.85), (7.0, 2.35), (6.4, 2.72), (5.85, 2.88)], fill=SEA, color=None)
    c.segment((6.35, 2.87), (10.58, 2.85), color="water", width=0.9)
    for p in ([(0.6, 5.3), (0.8, 4.6), (0.5, 4.0)], [(0.8, 4.6), (1.3, 4.3)], [(1.55, 4.6), (1.5, 3.8), (1.9, 3.3)]):
        c.path(p, color="ink", width=0.6)
    for x, y, r in ((2.35, 4.42, 0.13), (2.60, 4.02, 0.11), (2.82, 3.62, 0.12), (2.52, 4.20, 0.08)):
        c.polygon([(x - r, y - 0.6 * r), (x - 0.6 * r, y + 0.7 * r), (x + 0.4 * r, y + 0.8 * r), (x + r, y - 0.1 * r), (x + 0.3 * r, y - r)], fill=ROCK,
                  color="ink", width=0.6)
    tree(c, 3.55, 3.22, 1.35)
    tree(c, 5.35, 3.05, 1.15)
    for x in (4.3, 4.52):
        grass(c, x, 3.12, 0.36)
    flow(c, (2.55, 4.75), (3.05, 4.4), (3.02, 3.02))
    # the ring on land and the ring in the sea
    flow(c, (4.18, 2.72), (3.70, 3.2), (4.18, 3.85), color="plastid")
    flow(c, (4.62, 3.85), (5.10, 3.2), (4.62, 2.72), color="plastid")
    flow(c, (7.98, 2.10), (7.55, 2.4), (7.98, 2.66), color="plastid")
    flow(c, (8.42, 2.66), (8.85, 2.4), (8.42, 2.10), color="plastid")
    for x, y, t in ((8.05, 2.73, 15), (8.25, 2.70, -20), (8.45, 2.74, 40), (9.25, 2.70, 10), (9.6, 2.74, -30), (9.95, 2.69, 20), (7.75, 2.72, 0)):
        c.spline(oval(x, y, 0.09, 0.045, t, n=12), color="plastid", width=0.6, closed=True, fill=GREEN)
    flow(c, (5.75, 3.35), (6.5, 3.35), (7.15, 2.98))
    flow(c, (9.15, 2.5), (9.20, 1.9), (9.15, 1.32))
    flow(c, (9.2, 0.85), (4.0, 0.0), (1.05, 3.35), dash="dashed")
    words(c, 1.75, 5.75, "rain opens the rock", pos="right", gap=0)
    words(c, 4.45, 5.12, "plants and soil,", pos="center")
    words(c, 4.45, 4.78, "35 to 200 times", pos="center")
    words(c, 6.55, 3.62, "river", pos="center")
    words(c, 8.60, 3.15, "algae and water", pos="center")
    words(c, 9.30, 2.05, "to the mud", pos="right", gap=0)
    words(c, 5.2, 1.70, "back up, tens of", pos="center")
    words(c, 5.2, 1.36, "millions of years", pos="center")
