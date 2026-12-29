"""L1, Chapter 14, fig:l1-14-chapter-map. The path of the chapter in seven stops. Not to scale."""

from _l1_14 import (  # noqa: F401
    CODE, BARE, CORE, EDGE, GREEN, SOIL, WATER, butterfly, mangrove, slab, square, sun, tall, w, words)
from bhb.figlib import figure, tint


def pieces(c, x, y):
    square(c, x - 1.0, y - 0.42, 0.95)
    square(c, x + 0.12, y - 0.42, 0.5)
    square(c, x + 0.8, y - 0.42, 0.22)


def side(c, x, y):
    slab(c, x - 1.0, x + 1.0, y - 0.45, y - 0.3, SOIL, width=0.6)
    for q in (-0.82, -0.5, -0.18):
        tall(c, x + q, y - 0.3, 0.95, 0.19)
    sun(c, x + 0.68, y + 0.38, 0.13)
    c.arrow((x + 0.5, y + 0.22), (x + 0.1, y - 0.06), color="ink", width=0.8)


def rim(c, x, y):
    square(c, x - 0.48, y - 0.45, 0.96, 0.22)


def islet(c, x, y):
    c.polygon([(x - 0.95, y - 0.22), (x + 0.95, y - 0.22), (x + 0.95, y - 0.45), (x - 0.95, y - 0.45)], fill=WATER, color=None)
    c.segment((x - 0.95, y - 0.22), (x + 0.95, y - 0.22), color=tint("water", 0.1), width=0.8)
    mangrove(c, x, y - 0.22, 0.52)


def strip(c, x, y):
    c.polygon([(x - 0.98, y - 0.35), (x - 0.3, y - 0.35), (x - 0.3, y - 0.09), (x + 0.3, y - 0.09), (x + 0.3, y - 0.35),
               (x + 0.98, y - 0.35), (x + 0.98, y + 0.33), (x + 0.3, y + 0.33), (x + 0.3, y + 0.07), (x - 0.3, y + 0.07),
               (x - 0.3, y + 0.33), (x - 0.98, y + 0.33)], fill=GREEN, color="ink", width=0.8)
    butterfly(c, x, y + 0.3, 0.23, 90)


def road(c, x, y):
    c.polygon([(x - 0.28, y - 0.45), (x + 0.28, y - 0.45), (x + 0.07, y + 0.45), (x - 0.07, y + 0.45)], fill=tint("ink", 0.72),
              color="ink", width=0.8)
    for v0, v1 in ((-0.38, -0.2), (-0.08, 0.06), (0.16, 0.26)):
        c.segment((x, y + v0), (x, y + v1), color="white", width=1.2)
    for q in (-0.78, -0.5, 0.5, 0.78):
        tall(c, x + q, y - 0.42, 0.92, 0.17)


def same(c, x, y):
    square(c, x - 1.0, y - 0.45, 0.9, 0.18)
    for p in (0.12, 0.62):
        for q in (-0.45, 0.05):
            square(c, x + p, y + q, 0.4, 0.15, width=0.7)


TOP = [(1.2, pieces, ["A forest cut", "into squares"]), (3.8, side, ["The edge", "of the forest"]),
       (6.3, rim, ["Edge", "and core"]), (8.8, islet, ["Islands that", "were emptied"])]
LOW = [(2.1, strip, ["A strip", "that joins"]), (5.0, road, ["A road"]),
       (7.9, same, ["Less forest", "or more pieces"])]


@figure("l1-14-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. The top row, from left to right: three green squares of "
            "different size, titled a forest cut into squares; trees on the left and bare ground on the right "
            "with a sun, titled the edge of the forest; a square with a pale rim and a dark middle, titled edge "
            "and core; a small island with a mangrove tree, titled islands that were emptied. The bottom row, "
            "from left to right: two green squares joined by a strip, titled a strip that joins; a road between "
            "trees, titled a road; one large square beside four small ones, titled less forest or more pieces.")
def chapter_map(c):
    for y, stops in ((3.05, TOP), (0, LOW)):
        c.path([(0.1, y), (10.0, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.72)
            for k, line in enumerate(title):
                words(c, x, y - 0.32 - 0.38 * k, line)
