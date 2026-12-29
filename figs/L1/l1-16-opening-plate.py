"""L1, Chapter 16, fig:l1-16-opening-plate. A cut through a place by a village and the matter that moves. Not to scale."""

from _l1_16 import (CODE, GREEN, ROCK, SOIL, WATER, bend, buffalo, cloud, flow, grass, pat, rice, w, words)  # noqa: F401
from bhb.figlib import figure

GROUND = 2.35


@figure("l1-16-opening-plate", size=(w(1), 3.5), aspect="equal",
        alt="A drawn cut through a place by a village: a hill of grey rock, a buffalo on grass with a pat of dung behind it,"
            " a pond and rice plants. Arrows run from the air to the grass, from the buffalo to the air, from the dung into"
            " the soil, from the pond to a cloud and from the cloud to the hill.")
def opening_plate(c):
    c.view(0, 10.58, 0, 7.0)
    land = [(0, 0), (0, 4.6), (0.35, 4.95), (0.8, 5.05), (1.15, 4.7), (1.5, 4.2), (1.8, 4.0), (2.2, 3.2), (2.6, 2.7), (3.0, GROUND)]
    # soil, pond and rice field
    c.polygon([(0, 0), (0, GROUND), (7.0, GROUND), *bend((7.0, GROUND), (7.35, 1.25), (8.1, 1.2)),
               *bend((8.1, 1.2), (8.85, 1.25), (9.15, GROUND)), (9.35, GROUND), (9.4, 2.12), (10.58, 2.12), (10.58, 0)], fill=SOIL,
              color="ink", width=0.8)
    c.polygon([(7.11, 2.12), *bend((7.11, 2.12), (7.4, 1.25), (8.1, 1.2)), *bend((8.1, 1.2), (8.8, 1.25), (9.06, 2.12))],
              fill=WATER, color="water", width=0.7)
    c.polygon([(9.4, 2.12), (10.58, 2.12), (10.58, 2.25), (9.38, 2.25)], fill=WATER, color="water", width=0.6)
    c.polygon([*land, (3.5, 1.2), (4.6, 0.55), (6.0, 0.35), (10.58, 0.3), (10.58, 0)], fill=ROCK, color="ink", width=0.8)
    for p in ([(0.55, 4.6), (0.8, 3.9), (0.5, 3.2)], [(0.8, 3.9), (1.3, 3.6)], [(1.6, 3.4), (1.4, 2.6), (1.8, 2.0)],
              [(0.4, 2.2), (0.9, 1.7), (0.7, 1.0)], [(2.3, 2.3), (2.6, 1.5)], [(1.9, 1.1), (2.4, 0.7)]):
        c.path(p, color="ink", width=0.6)
    for x in (3.1, 4.3, 4.75, 5.2, 5.65, 6.35, 6.6, 6.86):
        grass(c, x, GROUND, 0.30 if x < 6 else 0.42)
    pat(c, 3.62, GROUND, 0.30)
    buffalo(c, 4.98, GROUND, 1.12)
    for x in (9.74, 10.10):
        rice(c, x, 2.12, 0.95)
    cloud(c, 7.15, 5.75, 0.62)
    # the arrows of matter
    flow(c, (7.05, 4.65), (7.10, 3.7), (6.72, 2.95))
    flow(c, (6.46, 2.95), (6.62, 3.7), (6.05, 4.55))
    flow(c, (3.62, 2.25), (3.70, 1.8), (3.62, 1.35))
    flow(c, (8.15, 2.30), (8.65, 3.6), (7.90, 5.45), color="water")
    flow(c, (6.30, 6.05), (3.6, 6.75), (1.15, 5.20), color="water")
    words(c, 7.05, 4.90, "carbon in")
    words(c, 6.02, 4.35, "carbon out", pos="left", gap=2)
    words(c, 3.75, 1.7, "dung", pos="right", gap=2)
    words(c, 8.45, 3.6, "water up", pos="right", gap=2)
    words(c, 3.95, 5.85, "rain", pos="center")
