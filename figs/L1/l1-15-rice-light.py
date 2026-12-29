"""L1, Chapter 15, fig:l1-15-rice-light. The light of a season on a square metre, cut into 210 equal parts. One part is in
the grain, by the numbers of est:l1-15-rice-light."""

from _l1_15 import CODE, rice, slab, sun, w, words  # noqa: F401
from bhb.figlib import figure, tint

ACROSS, DOWN = 15, 14
LIGHT, GRAIN = 100 * 20, 0.615 * 15.4
assert round(LIGHT / GRAIN / 10) * 10 == ACROSS * DOWN


@figure("l1-15-rice-light", size=(w(0.95), 3.0), aspect="equal",
        alt="On the left a sheaf of three rice plants with hanging ears of grain under a sun. On the right a large "
            "pale orange square made of 210 small squares, 15 in a row and 14 rows. One small square, in the lower "
            "right corner, is filled dark and stands for the grain. A label says that all squares together are the "
            "light of one season.")
def rice_light(c):
    c.view(0, 10.6, 0, 6.3)
    sun(c, 2.2, 5.45, 0.42)
    for x in (1.0, 2.0, 3.0):
        rice(c, x, 0.75, 3.2, 1.6)
    c.segment((0.2, 0.75), (4.1, 0.75), color="ink", width=1.0)
    words(c, 2.1, 0.32, "rice on one square metre")
    s, x0, y0 = 0.345, 5.0, 0.75
    for i in range(ACROSS):
        for j in range(DOWN):
            grain = i == ACROSS - 1 and j == 0
            slab(c, x0 + s * i, x0 + s * (i + 1), y0 + s * j, y0 + s * (j + 1), "ink" if grain else tint("rna", 0.8),
                 edge="white", width=0.8)
    words(c, x0 + s * ACROSS / 2, y0 + s * DOWN + 0.28, "all squares: the light of one season")
    words(c, x0 + s * ACROSS, 0.32, "one square: the grain", pos="left", gap=0)
