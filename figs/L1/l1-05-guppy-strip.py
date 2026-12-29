"""L1, Chapter 5, fig:l1-05-guppy-strip. The field test with guppies in four steps, as a drawing. The panels match
mech:l1-05-guppies. The fish are drawn much too large for the stream."""

from _l1_05 import CODE, WATER, bend, guppy, hunter, killifish, say, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
ROCK = tint("ink", 0.72)


def stream(c):
    """A pool above and a pool below, with a waterfall between them."""
    c.polygon([(0, 1.9), (3.4, 1.9), (3.6, 0.3), (7.8, 0.3), (7.8, -0.05), (0, -0.05)], fill=ROCK, color="ink", width=0.8)
    c.polygon([(0, 1.9), (3.3, 1.9), (3.3, 3.45), (0, 3.45)], fill=WATER, color=None)
    c.polygon([(3.6, 0.3), (7.8, 0.3), (7.8, 2.15), (3.6, 2.15)], fill=WATER, color=None)
    c.polygon(bend((3.3, 3.45), (3.85, 3.3), (4.0, 0.35), 20) + [(3.62, 0.35), (3.42, 1.9), (3.3, 1.9)], fill=WATER,
              color=None)
    c.segment((0, 3.45), (3.3, 3.45), color="water", width=1.0)
    c.segment((3.97, 2.15), (7.8, 2.15), color="water", width=1.0)
    for y, x in ((3.45, 4.0), (3.1, 3.86), (2.7, 3.72)):
        c.path(bend((3.3, y), (x - 0.15, y - 0.15), (x, 0.35), 20), color="water", width=1.0)


def weed(c, x, y, n):
    """n tufts of algae on the ground."""
    for k in range(n):
        for d in (-0.1, 0.0, 0.1):
            c.path(bend((x + 0.42 * k, y), (x + 0.42 * k + d * 0.4, y + 0.15), (x + 0.42 * k + d, y + 0.3), 6),
                   color="plastid", width=1.2)


def tank(c, x, y, words):
    c.polygon([(x - 1.6, y), (x + 1.6, y), (x + 1.6, y + 1.6), (x - 1.6, y + 1.6)], fill=WATER, color=None)
    c.path([(x - 1.6, y + 1.9), (x - 1.6, y), (x + 1.6, y), (x + 1.6, y + 1.9)], color="ink", width=1.0)
    c.segment((x - 1.6, y + 1.6), (x + 1.6, y + 1.6), color="water", width=1.0)
    guppy(c, x + 0.4, y + 1.05, s=0.6, male=False)
    guppy(c, x - 0.45, y + 0.42, s=0.55)
    say(c, x, y, words, pos="below", gap=3)


@figure("l1-05-guppy-strip", size=(w(1), 3.45), panels=4, cols=2, aspect="equal",
        alt="Four panels. Panel a: a stream falls from an upper pool with two small killifish and much algae to a"
            " lower pool with a long pike cichlid and three guppies. Panel b: an arrow leads from the lower pool"
            " to the upper one, where two guppies now swim. Panel c, years later: eight guppies crowd the upper"
            " pool, and few algae are left. Panel d: two equal glass tanks, one with grandchildren of fish from"
            " below and one with grandchildren of fish from above.")
def guppy_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(-0.05, 7.85, -0.1, 3.95)
    for p in (p1, p2, p3):
        stream(p)
        hunter(p, 6.1, 0.85, s=1.0, flip=True)
        guppy(p, 4.75, 1.65, s=0.38)
        guppy(p, 6.0, 1.68, s=0.38, male=False)
        guppy(p, 7.2, 1.68, s=0.38)
    for p in (p1, p2):
        weed(p, 0.35, 1.92, 7)
    weed(p3, 1.3, 1.92, 2)
    killifish(p1, 0.85, 3.02, s=0.55)
    killifish(p1, 2.3, 2.65, s=0.55, flip=True)
    p1.caption = "two pools"
    killifish(p2, 0.85, 2.65, s=0.55)
    guppy(p2, 1.9, 3.1, s=0.38)
    guppy(p2, 2.65, 2.62, s=0.38, male=False, flip=True)
    p2.path(bend((5.4, 2.4), (4.7, 4.3), (3.0, 3.62), 20), color="accent", width=1.6, arrow="->")
    p2.caption = "the move"
    for k, (x, y) in enumerate(((0.6, 3.18), (1.6, 3.2), (2.6, 3.16), (0.55, 2.74), (1.55, 2.76), (2.65, 2.72),
                                (0.75, 2.27), (2.55, 2.27))):
        guppy(p3, x, y, s=0.36, male=k % 2 == 0, flip=k in (1, 5, 6))
    p3.caption = "years later"
    tank(p4, 1.95, 0.95, "from below")
    tank(p4, 5.85, 0.95, "from above")
    p4.caption = "grandchildren in equal tanks"
