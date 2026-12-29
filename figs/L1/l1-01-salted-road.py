"""L1, Chapter 1, fig:l1-01-salted-road. The salted road of Kaspari, Chang and Weaver (2010) as a cut, with the ratio of
used salt tubes to used sugar tubes at the two ends. Not to scale: each step multiplies the distance by ten."""

import random

from _l1_01 import CODE, SOIL, slab, tree, w, words  # noqa: F401
from bhb.figlib import figure, tint

FLAGS = [(2.6, "1 m"), (5.0, "10 m"), (7.4, "100 m"), (9.8, "1,000 m")]
GRAINS = (44, 24, 11, 4)       # white grains in the soil around each flag, for the idea


def tube(c, x, y, salt, wide=0.13, high=0.42):
    slab(c, x - wide / 2, x + wide / 2, y, y + high, "accent" if salt else "white", width=0.7)
    slab(c, x - wide / 2 - 0.03, x + wide / 2 + 0.03, y + high, y + high + 0.08, tint("ink", 0.4), width=0.5)


@figure("l1-01-salted-road", size=(w(1), 2.65), aspect="equal",
        alt="A cut through a forest, with a road on the left and trees to the right. Four flags stand at 1, 10, 100 and"
            " 1,000 metres from the road, at equal distances in the drawing. White grains in the soil are many at the road"
            " and few at the last flag. Below the first flag are 1 filled tube for salt and 13 open tubes for sugar. Below"
            " the last flag are 1 filled tube for salt and 5 open tubes for sugar.")
def salted_road(c):
    slab(c, 0, 10.8, 2.0, 3.1, SOIL, width=0.9)
    c.polygon([(0, 3.1), (0, 3.28), (1.6, 3.28), (1.85, 3.1)], fill=tint("ink", 0.35), color="ink", width=0.9)
    c.segment((0.2, 3.28), (1.4, 3.28), color="white", width=1.0, dash="dashed")
    for x in (3.75, 6.2, 8.6):
        tree(c, x, 3.1, 1.75)
    r = random.Random(3)
    for (x, _), n in zip(FLAGS, GRAINS):
        lo, hi = max(x - 1.2, 1.95), min(x + 1.2, 10.75)
        made = []
        while len(made) < n:
            p = (r.uniform(lo, hi), r.uniform(2.1, 3.0))
            if all((p[0] - a) ** 2 + (p[1] - b) ** 2 > 0.018 for a, b in made):
                made.append(p)
        for p in made:
            c.circle(p, 0.045, fill="white", color="ink", width=0.45)
    for x, name in FLAGS:
        c.segment((x, 3.1), (x, 4.15), color="ink", width=1.1)
        c.polygon([(x, 4.15), (x + 0.42, 4.0), (x, 3.85)], fill="accent", color="ink", width=0.6)
        words(c, x, 4.45, name)
    words(c, 0.85, 3.62, "salted road")
    for x0, open_tubes in ((1.0, 13), (8.15, 5)):
        tube(c, x0, 0.95, True)
        for k in range(open_tubes):
            tube(c, x0 + 0.42 + 0.24 * k, 0.95, False)
        last = x0 + 0.42 + 0.24 * (open_tubes - 1)
        words(c, (x0 + last) / 2, 0.6, f"1 salt : {open_tubes} sugar")
    c.path([(2.6, 1.95), (2.6, 1.55)], color="muted", width=0.8, arrow="->")
    c.path([(9.8, 1.95), (9.35, 1.55)], color="muted", width=0.8, arrow="->")
