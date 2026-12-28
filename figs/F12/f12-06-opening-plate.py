"""F12, Chapter 6, fig:f12-06-opening-plate (index.md). The garden beside the house of the book, cut open. Above: tree, mushroom, compost, wall. Below: worms and threads."""

from _f12_06 import (BROWN, GOLD, SKY, SOIL, TOPSOIL, WOOD, cast, crumbs, grass, heap, leaf, line, litter, millipede, mushroom, rect, say, steam, stones, threads, tint, tree, w, woodlouse,
                     worm)
from bhb.figlib import figure

W, H = w(1), 3.55
G, B = 1.92, 1.02            # the surface and the foot of the dark soil


@figure("f12-06-opening-plate", size=(W, H), aspect="equal",
        alt="The garden beside a house, cut open. Above the ground stand the wall of the house, a tree that drops leaves, two mushrooms and a box of compost with a little steam. A woodlouse and a millipede walk on the fallen leaves. In the dark soil a worm sits in its burrow, a second worm crawls, and white threads run down from the mushrooms.")
def draw(c):
    c.view(0, W, 0, H)
    rect(c, 0, G, W, H, tint(SKY, 0.45))
    rect(c, 0, 0.02, W, G, SOIL)
    rect(c, 0, B, W, G, TOPSOIL)
    crumbs(c, 0.05, W - 0.05, B + 0.04, G - 0.06, 80, 1, keep=lambda x, y: not (3.3 < x < 4.5 and y < 1.34))
    stones(c, ((0.45, 0.30, 0.09), (2.05, 0.22, 0.07), (3.75, 0.52, 0.10), (4.95, 0.22, 0.08), (1.45, 0.72, 0.06)))
    # the house: its wall, its foot in the ground, a window and the edge of the roof
    rect(c, 4.55, G, W, 3.26, "white")
    c.path([(4.55, G - 0.22), (4.55, 3.22)], color="ink", width=4.0)
    c.path([(4.55, G), (W, G)], color="ink", width=3.0)
    c.path([(4.28, 3.05), (W, 3.52)], color="ink", width=5.0)
    rect(c, 4.82, 2.42, 5.14, 2.88, tint(GOLD, 0.45), "ink", 1.2)
    c.path([(4.98, 2.42), (4.98, 2.88)], width=0.9)
    # the tree and its roots
    tree(c, 0.70, G - 0.02, 1.62, 0.60, wide=0.11)
    for pts, k in ((((0.64, G), (0.45, 1.70), (0.16, 1.56)), 3.4), (((0.70, G), (0.72, 1.55), (0.62, 1.20), (0.66, 0.85)), 3.4), (((0.78, G), (0.98, 1.72), (1.22, 1.42)), 2.8),
                   (((0.68, 1.45), (0.48, 1.30), (0.34, 1.10)), 1.8)):
        line(c, *pts, color=BROWN, width=k)
    for x, y, a in ((1.74, 3.02, 200), (1.62, 2.52, 250), (2.12, 2.74, 320)):
        leaf(c, (x, y), a, 0.24, fill=GOLD, veins=2)
    # the compost box
    top = heap(c, 3.62, G + 0.02, 1.00, 0.62)
    for y in (0.04, 0.20, 0.36):
        rect(c, 3.08, G + y, 4.16, G + y + 0.10, WOOD, "ink", 0.8)
    for x in (3.08, 4.08):
        rect(c, x, G - 0.10, x + 0.09, G + 0.56, WOOD, "ink", 0.8)
    steam(c, 3.62, top + 0.06, 0.42)
    # threads and mushrooms
    for x, a, k in ((2.20, 265, 3), (2.40, 285, 8), (2.24, 235, 11)):
        threads(c, (x, G - 0.02), a, 0.30, k, depth=4, floor=B - 0.18, ceil=G - 0.05, x0=1.5, x1=3.05)
    grass(c, 0.95, 3.02, G, 1)
    mushroom(c, 2.20, G - 0.01, 0.42)
    mushroom(c, 2.46, G - 0.01, 0.30, lean=-8)
    litter(c, 0.98, 1.95, G - 0.02, 3, n=6)
    cast(c, 2.86, G + 0.01, 0.17)
    # worms
    line(c, (2.86, G - 0.06), (2.88, 1.45), (2.84, 0.95), (2.90, 0.42), color=tint(SOIL, 0.65), width=8.5)
    worm(c, ((2.87, 1.62), (2.88, 1.35), (2.83, 1.05), (2.88, 0.78)), wide=0.085)
    worm(c, ((3.42, 1.44), (3.62, 1.36), (3.84, 1.48), (4.08, 1.38), (4.24, 1.44)), wide=0.085)
    # the biters among the leaves
    woodlouse(c, (1.30, 2.13), 0.30, 176)
    millipede(c, ((1.74, 2.09), (1.88, 2.12), (2.00, 2.05), (2.05, 2.07)), wide=0.05)
    say(c, 3.62, 3.18, "compost")
    say(c, 1.40, 0.42, "threads of a fungus")
    c.path([(1.75, 0.55), (1.98, 1.06)], color="ink", width=0.6)
    say(c, 3.86, 1.18, "a worm")
    say(c, 2.98, 0.24, "a burrow", pos="right")
