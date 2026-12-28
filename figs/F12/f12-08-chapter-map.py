"""F12, Chapter 8, fig:f12-08-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _f12_08 import GREEN, RED, SOIL, bottle, dandelion, flying_seed, grass, head, heavy_seed, mower, rect, rosette, say, slabs, tree, turf, w
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.76), (1.96, 3.50), (3.70, W - 0.02)]


def crack(c, x, y):
    rect(c, x - 0.05, y - 0.22, x + 0.05, y - 0.08, SOIL)
    slabs(c, x - 0.62, x + 0.62, y - 0.22, y - 0.08, [(x, 0.10)])
    dandelion(c, x, y - 0.07, 0.27, 0.27, 0.7, 0.02)


def weed(c, x, y):
    for m, col, words in ((-1, RED, "no"), (1, GREEN, "yes")):
        rosette(c, x + m * 0.34, y - 0.12, 0.25, 0.7)
        c.circle((x + m * 0.34, y), 0.25, fill=None, color=col, width=2.0)


def wait(c, x, y):
    bottle(c, (x - 0.38, y + 0.05), 0.76, -10, k=0.8)


def mow(c, x, y):
    turf(c, x - 0.60, x - 0.24, y - 0.21, 0.20, "m1", 0.05)
    turf(c, x + 0.26, x + 0.62, y - 0.21, 0.36, "m2", 0.05)
    mower(c, x + 0.02, y - 0.21, 0.62)


def fall(c, x, y):
    flying_seed(c, (x - 0.28, y - 0.10), 0.34, 78, 0.9)
    heavy_seed(c, (x + 0.28, y - 0.04), 0.40, 25)


def shade(c, x, y):
    rect(c, x - 0.60, y - 0.24, x + 0.60, y - 0.18, SOIL, "ink", 0.7)
    tree(c, x, y - 0.18, 0.26, 0.21, "map", 0.7, 0.07)


@figure("f12-08-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The crack: 1 a plant in a crack, 2 what is a weed?, 3 seeds that wait. Grass and flower: 4 the mower, 5 seeds that fall. "
            "The tree: 6 a tree in the street. Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The crack", [("1  a plant in a crack", crack), ("2  what is a weed?", weed), ("3  seeds that wait", wait)]),
              ("Grass and flower", [("4  the mower", mow), ("5  seeds that fall", fall)]),
              ("The tree", [("6  a tree in the street", shade)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
