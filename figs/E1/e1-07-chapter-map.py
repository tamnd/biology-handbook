"""E1, Chapter 7, fig:e1-07-chapter-map. The path of the chapter in seven stops. Not to scale."""

import math

from _e1_07 import CODE, bead, bent, cup_of, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(0.95), 3.0)


def beads(c, x, y):
    cup_of(c, x, y - 0.28, 4, r=0.062, wide=0.74, high=0.56)


def bottles(c, x, y):
    for dx, fill in ((-0.32, "white"), (0.0, tint("accent", 0.5)), (0.32, "accent")):
        a = 0.12
        c.polygon([(x + dx - a, y - 0.27), (x + dx + a, y - 0.27), (x + dx + a, y), (x + dx - a, y)], fill=fill,
                  color=None)
        c.path([(x + dx - 0.055, y + 0.27), (x + dx - 0.055, y + 0.15), (x + dx - a, y + 0.06), (x + dx - a, y - 0.27),
                (x + dx + a, y - 0.27), (x + dx + a, y + 0.06), (x + dx + 0.055, y + 0.15), (x + dx + 0.055, y + 0.27)],
               color="ink", width=0.8)


def walk(c, x, y):
    for s in (-1, 1):
        c.segment((x - 0.42, y + 0.26 * s), (x + 0.42, y + 0.26 * s), color="ink", width=1.0)
    ys = [-0.08, 0.02, -0.05, 0.08, 0.0, 0.12, 0.05, 0.17, 0.1, 0.2, 0.26, 0.26]
    c.path([(x - 0.42 + 0.84 * k / 11, y + v) for k, v in enumerate(ys)], color="accent", width=1.3)


def tree(c, x, y):
    rows = [[0.0], [-0.13, 0.17], [-0.25, 0.0, 0.25], [-0.36, -0.14, 0.08, 0.3]]
    up = {(1, 0): 0, (1, 1): 0, (2, 0): 0, (2, 1): 0, (2, 2): 1, (3, 0): 0, (3, 1): 0, (3, 2): 1, (3, 3): 2}
    ht = [0.27, 0.09, -0.09, -0.27]
    for (r, k), p in up.items():
        c.segment((x + rows[r][k], y + ht[r]), (x + rows[r - 1][p], y + ht[r - 1]), color="ink", width=0.9)
    for r, row in enumerate(rows):
        for q in row:
            bead(c, x + q, y + ht[r], 0.045, 0)


def island(c, x, y):
    c.polygon(bent([(x - 0.4, y - 0.12), (x - 0.2, y + 0.1), (x + 0.05, y + 0.2), (x + 0.28, y + 0.06), (x + 0.4, y - 0.12),
                    (x, y - 0.17)]), fill=tint("ink", 0.8), color="ink", width=0.9)
    bead(c, x - 0.1, y + 0.02, 0.055, 0)
    bead(c, x + 0.1, y + 0.02, 0.055, 1)
    c.path([(x - 0.45 + 0.9 * k / 24, y - 0.25 + 0.018 * math.sin(k * math.pi / 3)) for k in range(25)], color="muted",
           width=0.9)


def neck(c, x, y):
    for s in (-1, 1):
        c.path([(x + s * 0.38, y + 0.3), (x + s * 0.3, y + 0.12), (x + s * 0.08, y + 0.03), (x + s * 0.08, y - 0.06),
                (x + s * 0.3, y - 0.14), (x + s * 0.38, y - 0.29)], color="ink", width=1.0)
    for dx, dy, k in ((-0.2, 0.24, 0), (-0.05, 0.25, 1), (0.1, 0.24, 2), (0.24, 0.24, 1), (-0.1, 0.13, 3), (0.06, 0.13, 0),
                      (0.0, -0.01, 0), (-0.2, -0.24, 0), (-0.05, -0.24, 0), (0.1, -0.24, 0), (0.24, -0.24, 0)):
        bead(c, x + dx, y + dy, 0.052, k, width=0.5)


def scales(c, x, y, wide=0.33):
    c.segment((x, y - 0.27), (x, y + 0.22), color="ink", width=1.1)
    c.segment((x - 0.14, y - 0.27), (x + 0.14, y - 0.27), color="ink", width=1.4)
    c.segment((x - wide, y + 0.18), (x + wide, y + 0.18), color="ink", width=1.1)
    for s, kind in ((-1, 1), (1, 0)):
        q = x + s * wide
        c.path([(q - 0.13, y - 0.08), (q, y + 0.18), (q + 0.13, y - 0.08)], color="ink", width=0.7)
        c.segment((q - 0.15, y - 0.08), (q + 0.15, y - 0.08), color="ink", width=1.4)
        bead(c, q, y - 0.015, 0.055, kind)


TOP = [(beads, "a cup of beads"), (bottles, "107 bottles"), (walk, "variety is lost"), (tree, "one copy takes all")]
LOW = [(island, "a few who arrive"), (neck, "the neck of the bottle"), (scales, "chance and advantage")]


@figure("e1-07-chapter-map", size=SIZE, aspect="equal",
        alt="A path with seven stops in two rows. The top row, from left to right: a cup with beads, titled a cup of"
            " beads; a row of three bottles, titled 107 bottles; a line that goes up and down between two borders,"
            " titled variety is lost; lines of descent that join in one dot, titled one copy takes all. The bottom row,"
            " from left to right: an island with two dots, titled a few who arrive; the neck of a bottle, titled the"
            " neck of the bottle; a pair of scales, titled chance and advantage.")
def chapter_map(c):
    wid, hei = sheet(c, *SIZE)
    n = 0
    for y, stops in ((1.95, TOP), (0.45, LOW)):
        c.path([(0.03, y), (wid - 0.03, y)], color="muted", width=1.2, arrow="->")
        step = (wid - 0.1) / len(stops)
        for k, (icon, title) in enumerate(stops):
            n += 1
            x = 0.02 + step * (k + 0.5)
            icon(c, x, y + 0.55)
            c.point((x, y), color="ink", r=2.2)
            words(c, x, y - 0.18, str(n), color="muted")
            words(c, x, y - 0.36, title)
