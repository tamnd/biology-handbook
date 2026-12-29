"""L1, Chapter 1, fig:l1-01-chapter-map. The path of the chapter in seven stops. Not to scale."""

from _l1_01 import CODE, SOIL, WATER, ant, pins, plots, road, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint


def bricks(c, x, y):
    for r in range(4):
        for k in range(-2, 3):
            x0, x1 = x + 0.46 * (k - 0.5 * (r % 2)), x + 0.46 * (k + 1 - 0.5 * (r % 2))
            x0, x1 = max(x0, x - 0.9), min(x1, x + 0.9)
            if x1 > x0:
                slab(c, x0, x1, y - 0.42 + 0.22 * r, y - 0.2 + 0.22 * r, tint("membrane", 0.72), edge="muted", width=0.5)
    ant(c, x - 0.05, y + 0.02, 0.4, 12, fill="accent")


def squares(c, x, y):
    slab(c, x - 0.45, x + 0.45, y - 0.42, y + 0.48, tint("plastid", 0.85), width=0.9)
    for k in (1, 2):
        c.segment((x - 0.45 + 0.3 * k, y - 0.42), (x - 0.45 + 0.3 * k, y + 0.48), color="muted", width=0.6)
        c.segment((x - 0.45, y - 0.42 + 0.3 * k), (x + 0.45, y - 0.42 + 0.3 * k), color="muted", width=0.6)
    for q, v in ((0.08, 0.1), (0.2, 0.19), (0.07, 0.23), (0.22, 0.05), (0.37, 0.22), (0.5, 0.52), (0.82, 0.74), (0.74, 0.83),
                 (0.68, 0.68), (0.4, 0.08)):
        c.circle((x - 0.45 + q, y - 0.42 + v), 0.045, fill="ink", color=None)


def nested(c, x, y):
    for s, k in ((0.9, 0.9), (0.56, 0.72), (0.24, 0.3)):
        slab(c, x - 0.5, x - 0.5 + s * 1.05, y - 0.44, y - 0.44 + s, tint("accent", k), width=0.9)


def two_ponds(c, x, y):
    for q, fill in ((-0.52, WATER), (0.52, tint("plastid", 0.35))):
        c.polygon([(x + q - 0.42, y + 0.12), (x + q + 0.42, y + 0.12), (x + q + 0.24, y - 0.32), (x + q - 0.24, y - 0.32)],
                  fill=fill, color="ink", width=0.9)
    c.path([(x - 1.1, y + 0.2), (x - 0.98, y + 0.2), (x - 0.94, y + 0.12)], color="ink", width=0.9)
    c.path([(x - 0.1, y + 0.12), (x - 0.07, y + 0.2), (x + 0.07, y + 0.2), (x + 0.1, y + 0.12)], color="ink", width=0.9)
    c.path([(x + 0.94, y + 0.12), (x + 0.98, y + 0.2), (x + 1.1, y + 0.2)], color="ink", width=0.9)


TOP = [(1.1, bricks, ["Ants on", "one wall"]), (3.7, squares, ["Counting", "in squares"]),
       (6.3, nested, ["The answer", "changes with scale"]), (8.9, pins, ["A survey of", "salt and ants"])]
LOW = [(2.1, road, ["A salted", "road"]), (5.0, plots, ["Salt on the", "forest floor"]),
       (7.9, two_ponds, ["Two ponds", "side by side"])]


@figure("l1-01-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. The top row, from left to right: an ant on a wall of bricks; a grid of"
            " squares with dots; three squares, one inside the other; a coast line with three pins. The bottom row: a"
            " road beside trees, with grains of salt in the soil; two square plots with drops; two ponds, one pale and one dark.")
def chapter_map(c):
    for y, stops, x0, x1 in ((3.05, TOP, 0.1, 10.0), (0, LOW, 0.1, 10.0)):
        c.path([(x0, y), (x1, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.72)
            for k, line in enumerate(title):
                words(c, x, y - 0.32 - 0.38 * k, line)
