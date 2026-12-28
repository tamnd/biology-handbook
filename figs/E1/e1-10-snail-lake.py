"""E1, Chapter 10, fig:e1-10-snail-lake (05-a-snail-with-two-ways.md). The life of the parasite of the mud snail, in a
cut through the edge of a lake. Our own drawing."""

from _e1_10 import CODE, MUD, duck, sheet, snail, w, words  # noqa: F401
from bhb.figlib import figure, tint

WATER = 6.1
FLOOR = [(0.0, 6.55), (0.55, 6.2), (0.95, 5.2), (1.4, 3.7), (2.0, 2.95), (3.0, 2.75), (5.0, 2.7), (6.9, 2.65),
         (7.6, 2.4), (8.3, 1.75), (9.0, 1.25), (10.0, 1.05), (11.5, 1.0), (13.4, 1.0)]
EGGS = [(0.0, 0.0), (0.16, 0.1), (0.3, -0.05), (0.1, -0.14), (-0.14, 0.12), (0.24, 0.24)]


@figure("e1-10-snail-lake", size=(w(1), 7.6 / 2.54), aspect="equal",
        alt="A cut through the edge of a lake. The bottom slopes from the shore on the left down to deep water on "
            "the right. A duck swims over the shallow water. Arrows make a circle in the shallow part: from the "
            "duck, eggs fall to the mud; a snail on the mud eats the eggs; the snail fills with cysts; and the "
            "duck eats the snail. Below the shallow part stands the text shallow: more parasites, more sex. In "
            "deep water, where the duck does not reach, there are only snails, and the text says deep: few "
            "parasites, mostly clones.")
def snail_lake(c):
    sheet(c, 13.4, 7.6)
    ground = FLOOR + [(13.4, 0.0), (0.0, 0.0)]
    c.polygon(ground, fill=MUD, color=None)
    c.polyline(FLOOR, color="ink", width=1.0)
    c.segment((0.62, WATER), (13.4, WATER), color="ink", width=1.0)
    for x in (8.3, 10.2, 12.0):
        c.segment((x, WATER - 0.2), (x + 0.7, WATER - 0.2), color="light", width=1.0)
    duck(c, 4.3, WATER + 0.05, 1.05)
    snail(c, 2.95, 2.78, 0.56, facing=-1)
    snail(c, 5.9, 2.7, 0.56, facing=-1, cysts=True)
    c.arrow((3.35, 5.65), (2.35, 3.8), color="accent", width=1.3)
    for a, b in EGGS:
        c.circle((1.95 + a, 3.25 + b), 0.05, color="ink", width=0.6, fill="accent")
    c.arrow((3.85, 3.25), (4.9, 3.25), color="accent", width=1.3)
    c.arrow((6.0, 4.05), (5.1, 5.65), color="accent", width=1.3)
    words(c, 2.7, 4.95, "eggs fall", pos="left")
    words(c, 4.15, 4.2, "the worm grows")
    words(c, 5.75, 4.95, "the duck eats the snail", pos="right")
    words(c, 4.4, 1.75, "shallow: more parasites,")
    words(c, 4.4, 1.3, "more sex")
    for x, f in ((9.3, 1), (11.0, -1), (12.5, 1)):
        snail(c, x, 1.03, 0.5, facing=f, fill=tint("ink", 0.62))
    words(c, 10.9, 3.3, "deep: few parasites,")
    words(c, 10.9, 2.85, "mostly clones")
