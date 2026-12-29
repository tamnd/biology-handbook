"""P1, Chapter 1, fig:p1-01-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _p1_01 import HEART, STEM, WATER, YELLOW, ball, bean_seed, blade, box, co2, gas, h2o, head, line, o2, ring, root, say, sh, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.88, 3.56), (3.78, W - 0.02)]


def dries(c, x, y):
    bean_seed(c, x - 0.42, y, 0.42)
    c.arrow((x - 0.14, y), (x + 0.16, y), color="ink", width=1.1)
    bean_seed(c, x + 0.42, y, 0.28)


def no_soil(c, x, y):
    c.polygon([(x - 0.17, y - 0.20), (x + 0.17, y - 0.20), (x + 0.17, y + 0.03), (x - 0.17, y + 0.03)], fill=WATER, color=None)
    root(c, x, y + 0.04, 0.20, side=4, wide=0.03, seed="map2", spread=0.45)
    line(c, (x, y), (x + 0.01, y + 0.12), (x, y + 0.20), color=STEM, width=2.0)
    for m in (1, -1):
        blade(c, HEART, x, y + 0.13, 0.24, 90 - m * 66, veins=False)
    c.path([(x - 0.17, y + 0.10), (x - 0.17, y - 0.20), (x + 0.17, y - 0.20), (x + 0.17, y + 0.10)], color="ink", width=1.0)


def from_air(c, x, y):
    blade(c, HEART, x + 0.02, y, 0.52, 0)
    co2(c, x - 0.52, y, 0.055)
    gas(c, (x - 0.36, y), (x - 0.06, y))


def account(c, x, y):
    co2(c, x - 0.52, y + 0.09, 0.055)
    h2o(c, x - 0.52, y - 0.10, 0.055)
    c.arrow((x - 0.30, y), (x + 0.02, y), color="ink", width=1.1)
    ring(c, x + 0.24, y, 0.13)
    o2(c, x + 0.56, y, 0.06)


def mark(c, x, y):
    ball(c, x - 0.34, y, 0.15, "O")
    ball(c, x + 0.04, y, 0.15, "O", marked=True)
    ball(c, x + 0.42, y, 0.15, "O")


def two(c, x, y):
    box(c, x - 0.62, y - 0.22, x, y + 0.24, fill="white", width=0.7)
    box(c, x, y - 0.22, x + 0.62, y + 0.24, fill=tint("ink", 0.45), width=0.7)
    line(c, (x - 0.31, y - 0.21), (x - 0.31, y + 0.02), color=STEM, width=2.0)
    for m in (1, -1):
        blade(c, HEART, x - 0.31, y, 0.21, 90 - m * 60, veins=False)
    p = sh.spline([(x + 0.31, y - 0.21), (x + 0.33, y - 0.02), (x + 0.29, y + 0.12), (x + 0.34, y + 0.18), (x + 0.39, y + 0.13)], 10)
    c.path(p, color=YELLOW, width=2.2)


def own(c, x, y):
    c.polygon([(x - 0.17, y - 0.02), (x - 0.12, y - 0.24), (x + 0.12, y - 0.24), (x + 0.17, y - 0.02)], fill=tint("rna", 0.66), color="ink", width=0.8)
    line(c, (x, y - 0.02), (x, y + 0.14), color=STEM, width=2.0)
    for m in (1, -1):
        blade(c, HEART, x, y + 0.09, 0.22, 90 - m * 62, veins=False)
    c.segment((x - 0.36, y - 0.26), (x + 0.36, y - 0.26), color="ink", width=1.6)


@figure("p1-01-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The matter: 1 a bean dries, 2 no soil. The atoms: 3 carbon from the air, 4 the account of atoms, 5 atoms "
            "with a mark. One bean: 6 light and dark, 7 your own bean. Arrows lead from group to group. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The matter", [("1  a bean dries", dries), ("2  no soil", no_soil)]),
              ("The atoms", [("3  carbon from the air", from_air), ("4  account of atoms", account), ("5  atoms with a mark", mark)]),
              ("One bean", [("6  light and dark", two), ("7  your own bean", own)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
