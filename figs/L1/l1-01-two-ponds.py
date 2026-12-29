"""L1, Chapter 1, fig:l1-01-two-ponds. A clear pond and a green pond in a cut, and four levels at which to explain them.
The numbers of animals stand for the idea. Not to scale."""

import random

from _l1_01 import CODE, LEAF, SOIL, WATER, fish, ladder, rice, w, words  # noqa: F401
from bhb.figlib import figure, tint

TOP = 5.1
PONDS = ((0.35, 4.55), (5.25, 9.45))      # the ends of the water


def basin(x0, x1):
    """The outline of the water of a pond, 5 units wide at most."""
    return [(x0, TOP), (x1, TOP), (x1 - 0.45, 4.2), (x1 - 1.1, 3.35), (x0 + 1.1, 3.35), (x0 + 0.45, 4.2)]


@figure("l1-01-two-ponds", size=(w(1), 3.5), aspect="equal",
        alt="Two ponds in a cut, side by side, with a path between them. The left pond has pale water, a plate far down, one"
            " large fish, two small fish and many water fleas. The right pond is dark with algae, with the plate near the"
            " surface, five small fish, no large fish and one water flea. An arrow from a field brings phosphorus. Below is"
            " a ladder of four steps with the words conditions, numbers, food web, energy and matter.")
def two_ponds(c):
    ground = [(0, TOP + 0.2)]
    for x0, x1 in PONDS:
        b = basin(x0, x1)
        ground += [(x0 - 0.12, TOP + 0.2), b[0], b[5], b[4], b[3], b[2], b[1], (x1 + 0.12, TOP + 0.2)]
    c.polygon(ground + [(11.0, TOP + 0.2), (11.0, 2.95), (0, 2.95)], fill=SOIL, color=None)
    r = random.Random(5)
    for k, (x0, x1) in enumerate(PONDS):
        c.polygon(basin(x0, x1), fill=(WATER, tint("plastid", 0.55))[k], color=None)
        c.path([(x0 - 0.12, TOP + 0.2)] + [basin(x0, x1)[i] for i in (0, 5, 4, 3, 2, 1)] + [(x1 + 0.12, TOP + 0.2)],
               color="ink", width=1.0)
        c.segment((x0, TOP), (x1, TOP), color=tint("water", 0.1), width=0.9)
        words(c, (x0 + x1) / 2, 5.75, ("clear pond", "green pond")[k])
        px, deep = x0 + 1.05, (3.95, 4.88)[k]
        c.segment((px, TOP + 0.22), (px, deep), color="ink", width=0.8)
        c.segment((px - 0.24, deep), (px + 0.24, deep), color="ink", width=3.2)
        c.segment((px - 0.22, deep), (px + 0.22, deep), color="white", width=2.0)
    for x0, x1 in ((0, 0.23), (4.67, 5.13), (9.57, 11.0)):
        c.segment((x0, TOP + 0.2), (x1, TOP + 0.2), color="ink", width=1.0)
    fish(c, 2.75, 4.2, 0.62)
    fish(c, 1.95, 3.6, 0.2, -1)
    fish(c, 3.2, 3.6, 0.2)
    for x, y in ((1.75, 4.85), (2.15, 4.75), (2.55, 4.88), (3.0, 4.8), (3.4, 4.9), (3.75, 4.65), (3.95, 4.88), (1.72, 4.4),
                 (3.85, 4.3), (2.4, 3.55), (2.72, 3.68), (1.75, 4.1)):
        c.circle((x, y), 0.05, fill="accent", color="ink", width=0.4)
    small = [(6.95, 4.55, 1), (7.9, 4.75, -1), (7.3, 3.95, -1), (8.35, 4.25, 1), (6.55, 3.72, 1)]
    for x, y, f in small:
        fish(c, x, y, 0.2, f)
    made = []
    while len(made) < 95:
        x, y = r.uniform(5.35, 9.35), r.uniform(3.42, 5.02)
        t = (TOP - y) / (TOP - 3.35)
        ok = 5.32 + 1.15 * t < x < 9.38 - 1.15 * t and all(abs(x - a) > 0.3 or abs(y - b) > 0.17 for a, b, _ in small)
        if ok and not (6.0 < x < 6.6 and y > 4.75) and all((x - a) ** 2 + (y - b) ** 2 > 0.012 for a, b in made):
            made.append((x, y))
    for p in made:
        if abs(p[0] - 7.75) > 0.13 or abs(p[1] - 3.6) > 0.13:
            c.circle(p, 0.04, fill=LEAF, color=None)
    c.circle((7.75, 3.6), 0.05, fill="accent", color="ink", width=0.4)
    for x in (9.95, 10.22, 10.5):
        rice(c, x, TOP + 0.2, 0.62)
    c.path([(10.4, 5.05), (9.95, 4.75), (9.35, 4.62)], color="accent", width=1.6, arrow="->")
    words(c, 9.95, 3.95, "phosphorus")
    ladder(c, 0.3, 0.55, 2.55, 0.4)
