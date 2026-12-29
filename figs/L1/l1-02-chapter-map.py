"""L1, Chapter 2, fig:l1-02-chapter-map. The path of the chapter in seven stops. Not to scale."""

from _l1_02 import (AIR, CODE, GROUP, LEAF, PALE_LEAF, SAND, SOIL, cactus_stem, cloud, rect, sun, tree, tuft,  # noqa: F401
                    w)
from bhb.figlib import figure, tint


def shadow_stick(c, x, y):
    sun(c, x + 0.27, y + 0.18, r=0.06)
    c.segment((x - 0.38, y - 0.13), (x + 0.38, y - 0.13), color="ink", width=0.8)
    c.segment((x - 0.05, y - 0.13), (x - 0.05, y + 0.12), color="ink", width=2.0)
    c.segment((x - 0.05, y - 0.13), (x - 0.32, y - 0.13), color="accent", width=3.0)


def rising(c, x, y):
    cloud(c, x, y + 0.07, s=0.18, rain=4, fall=0.14)
    for q in (-0.32, 0.32):
        c.path([(x + q, y - 0.13), (x + q, y + 0.20)], color="accent", width=1.3, arrow="->")


def mountain(c, x, y):
    c.polygon([(x - 0.40, y - 0.14), (x - 0.05, y + 0.22), (x + 0.40, y - 0.14)], fill=SOIL, color="ink", width=0.9)
    tree(c, x - 0.33, y - 0.13, 0.17, crown=0.06, width=0.5)
    tuft(c, x + 0.27, y - 0.05, s=0.09)


def seasons(c, x, y):
    c.segment((x - 0.38, y - 0.14), (x + 0.38, y - 0.14), color="ink", width=0.8)
    for k, h in enumerate((0.03, 0.03, 0.07, 0.20, 0.33, 0.36, 0.22, 0.06)):
        rect(c, x - 0.35 + 0.09 * k, y - 0.14, x - 0.28 + 0.09 * k, y - 0.14 + h, fill=tint("water", 0.35), color="ink",
             width=0.5)


def axes(c, x, y):
    for i, j, k in ((0, 0, 9), (1, 0, 6), (2, 0, 4), (1, 1, 7), (2, 1, 3), (2, 2, 1)):
        rect(c, x - 0.24 + 0.18 * i, y - 0.13 + 0.13 * j, x - 0.06 + 0.18 * i, y + 0.13 * j, fill=GROUP[k], color="white",
             width=0.5)
    c.path([(x - 0.27, y - 0.15), (x + 0.38, y - 0.15)], color="ink", width=0.8, arrow="->")
    c.path([(x - 0.27, y - 0.15), (x - 0.27, y + 0.30)], color="ink", width=0.8, arrow="->")


def fire(c, x, y):
    tree(c, x - 0.24, y - 0.13, 0.38, crown=0.13, width=0.6)
    c.segment((x - 0.40, y - 0.13), (x + 0.40, y - 0.13), color="ink", width=0.8)
    for q, s in ((0.06, 0.8), (0.21, 1.0), (0.34, 0.7)):
        c.spline([(x + q - 0.055 * s, y - 0.12), (x + q - 0.06 * s, y - 0.02 * s), (x + q, y + 0.16 * s),
                  (x + q + 0.05 * s, y - 0.01 * s), (x + q + 0.045 * s, y - 0.12)], color="accent", width=0.9,
                 fill=tint("accent", 0.6), closed=True)


def alike(c, x, y):
    for q in (-0.2, 0.2):
        cactus_stem(c, x + q, y - 0.13, 0.40, 0.055, ribs=3, width=0.7, fill=LEAF if q < 0 else PALE_LEAF)
        for s in (-1, 1):
            c.path([(x + q + s * 0.055, y), (x + q + s * 0.12, y), (x + q + s * 0.12, y + 0.14)], color="ink", width=3.4,
                   smooth=True)
            c.path([(x + q + s * 0.055, y), (x + q + s * 0.12, y), (x + q + s * 0.12, y + 0.135)],
                   color=LEAF if q < 0 else PALE_LEAF, width=2.2, smooth=True)
    c.segment((x - 0.38, y - 0.13), (x + 0.38, y - 0.13), color="ink", width=0.8)


TOP = [(0.60, shadow_stick, ["The shadow", "of a stick"]), (1.92, rising, ["Rising air", "and rain"]),
       (3.24, mountain, ["Two sides", "of a mountain"]), (4.56, seasons, ["Rain that", "has a season"])]
LOW = [(1.10, axes, ["Biomes", "on two axes"]), (2.60, fire, ["Forest or", "savanna"]),
       (4.10, alike, ["Plants that", "look alike"])]


@figure("l1-02-chapter-map", size=(w(1), 2.7), aspect="equal",
        alt="A path with seven stops in two rows. The top row, from left to right: a stick and its shadow; a cloud with"
            " rain between two arrows of rising air; a mountain with a tree on one side and grass on the other; bars of"
            " monthly rain. The bottom row: coloured cells on two axes; a tree beside flames; two ribbed plants of the"
            " same shape.")
def chapter_map(c):
    c.view(0, w(1), 0, 2.7)
    for y, stops in ((1.88, TOP), (0.50, LOW)):
        c.path([(0.08, y), (w(1) - 0.08, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.36)
            for k, line in enumerate(title):
                c.text((x, y - 0.16 - 0.165 * k), "\\strut " + line, pos="center")
