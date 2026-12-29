"""B1, Chapter 5, fig:b1-05-chapter-map (index.md). Five sections in three groups, with a small picture for each."""

from _b1_05 import BLACK, GREEN, GREY, MUD, PALE, PURPLE, RUST, WATER, head, jar, pair, rod, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.24
BH = 0.86
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def column(c, x, y):
    jar(c, x, y - 0.24, 0.42, 0.42, [(0.4, BLACK), (0.16, GREEN), (0.16, PURPLE), (0.12, RUST), (0.2, WATER)], room=0.04)


def boxes(c, x, y):
    for k, f in enumerate((GREEN, tint("rna", 0.45), PURPLE, PALE)):
        u, v = x - 0.36 + 0.37 * (k % 2), y + 0.02 - 0.22 * (k // 2)
        c.polygon([(u, v), (u + 0.35, v), (u + 0.35, v + 0.20), (u, v + 0.20)], fill=f, color="ink", width=0.7)


def meal(c, x, y):
    c.polygon(rod(x + 0.22, y, 0.52, 0.24), fill=GREY, color="ink", width=0.8)
    for u, v in ((-0.52, 0.09), (-0.44, -0.08), (-0.32, 0.03), (-0.62, -0.04)):
        c.circle((x + u, y + v), 0.045, fill=RUST, color="ink", width=0.6)
    c.arrow((x - 0.22, y), (x - 0.06, y), width=1.2)


def breath(c, x, y):
    for k in range(4):
        u = x - 0.48 + 0.32 * k
        c.circle((u, y), 0.10, fill=PALE if k < 3 else GREY, color="ink", width=0.8)
        if k < 3:
            c.arrow((u + 0.11, y), (u + 0.21, y), width=1.0)


def two(c, x, y):
    c.polygon(rod(x - 0.36, y, 0.46, 0.26), fill=GREY, color="ink", width=0.8)
    c.polygon(rod(x + 0.38, y, 0.52, 0.17), fill=PALE, color="ink", width=0.8)
    pair(c, x - 0.03, y + 0.07, 0.026)
    pair(c, x + 0.02, y - 0.06, 0.026)


@figure("b1-05-chapter-map", size=(W, H), aspect="equal",
        alt="A map with five numbered boxes in three groups. The jar: 1 a column of mud, 2 four ways to live. One cell: 3 odd meals, 4 other breath. Two cells: 5 shared meals. "
            "Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The jar", [("1  a column of mud", column), ("2  four ways to live", boxes)]),
              ("One cell", [("3  odd meals", meal), ("4  other breath", breath)]),
              ("Two cells", [("5  shared meals", two)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, items) in zip(COLS, groups, strict=True):
        n = len(items)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(items):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
