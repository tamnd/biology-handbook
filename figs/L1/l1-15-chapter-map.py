"""L1, Chapter 15, fig:l1-15-chapter-map. The path of the chapter in seven stops. Not to scale."""

from _l1_15 import (CODE, GREEN, HEAT, MUD, ROLE, WATER, bottle, carp, heat, rice, slab, sun, tiger, w,  # noqa: F401
                    weed)
from bhb.figlib import figure, tint


def field(c, x, y):
    rice(c, x - 0.25, y - 0.62, 1.2, 0.9)
    sun(c, x + 0.62, y + 0.42, 0.17, 8, 0.7)


def bottles(c, x, y):
    c.segment((x - 0.75, y + 0.62), (x + 0.75, y + 0.62), color="ink", width=0.9)
    for dx, dark in ((-0.36, False), (0.36, True)):
        c.segment((x + dx, y + 0.62), (x + dx, y + 0.5), color="ink", width=0.7)
        bottle(c, x + dx, y - 0.06, 0.56, dark, 0.8)


def lake(c, x, y):
    basin = [(x - 0.95, y + 0.3), (x - 0.7, y - 0.15), (x - 0.25, y - 0.42), (x + 0.3, y - 0.42), (x + 0.72, y - 0.15),
             (x + 0.95, y + 0.3)]
    c.polygon([(x - 1.0, y + 0.3)] + basin + [(x + 1.0, y + 0.3), (x + 1.0, y - 0.66), (x - 1.0, y - 0.66)], fill=MUD,
              color="ink", width=0.7)
    c.polygon(basin, fill=WATER, color="ink", width=0.8)
    weed(c, x - 0.35, y - 0.4, 0.55, width=0.7)
    carp(c, x + 0.28, y - 0.02, 0.24, width=0.6)


def meal(c, x, y):
    carp(c, x, y - 0.02, 0.5, width=0.8)
    c.arrow((x + 1.05, y - 0.02), (x + 0.58, y - 0.02), color="ink", width=1.0)
    heat(c, x - 0.05, y + 0.3, 0.45, 90, waves=1.5, amp=0.06, width=1.1)
    c.arrow((x - 0.35, y - 0.2), (x - 0.62, y - 0.58), color="ink", width=0.9)


def river(c, x, y):
    c.polygon([(x - 1.0, y + 0.42), (x - 0.4, y + 0.42), (x - 0.2, y + 0.16), (x + 0.2, y + 0.16), (x + 0.35, y + 0.05),
               (x + 1.0, y + 0.05), (x + 1.0, y - 0.05), (x + 0.35, y - 0.05), (x + 0.2, y - 0.16), (x - 0.2, y - 0.16),
               (x - 0.4, y - 0.42), (x - 1.0, y - 0.42)], fill=GREEN, color="ink", width=0.8)


def two_pyramids(c, x, y):
    for k, h in enumerate((0.62, 0.36, 0.14)):
        slab(c, x - 0.68 - h / 2 * 1.3, x - 0.68 + h / 2 * 1.3, y - 0.42 + 0.28 * k, y - 0.14 + 0.28 * k, ROLE["PHC"[k]],
             width=0.8)
        slab(c, x + 0.62 - 0.5 * (0.2, 0.52, 0.86)[k], x + 0.62 + 0.5 * (0.2, 0.52, 0.86)[k], y - 0.42 + 0.28 * k,
             y - 0.14 + 0.28 * k, ROLE["PHC"[k]], width=0.8)


def face(c, x, y):
    tiger(c, x, y, 0.62, 0.7)


TOP = [(1.15, field, ["Light on", "a rice field"]), (3.85, bottles, ["Two bottles", "in a pond"]),
       (6.55, lake, ["The energy", "of one lake"]), (9.25, meal, ["The energy", "of a meal"])]
LOW = [(1.8, river, ["A river", "that narrows"]), (5.2, two_pyramids, ["Pyramids"]), (8.6, face, ["Big fierce", "animals"])]


@figure("l1-15-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. The top row, from left to right: a rice plant under a sun, titled "
            "light on a rice field; a clear and a dark bottle on a string, titled two bottles in a pond; a lake in "
            "cut, titled the energy of one lake; a fish with an arrow in and arrows out, titled the energy of a meal. "
            "The bottom row: a band that gets thinner to the right, titled a river that narrows; a pyramid beside a "
            "pyramid on its head, titled pyramids; a striped tiger's face, titled big fierce animals.")
def chapter_map(c):
    for y, stops in ((3.25, TOP), (0, LOW)):
        c.path([(0.1, y), (10.4, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.95)
            for k, line in enumerate(title):
                c.text((x, y - 0.32 - 0.38 * k), "\\strut " + line, pos="center", size="footnotesize")
