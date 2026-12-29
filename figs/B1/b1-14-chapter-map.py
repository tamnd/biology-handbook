"""B1, Chapter 14, fig:b1-14-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _b1_14 import GREY, PALE, RED, antibody, bar, basin, head, microbe, person, say, w
from bhb.figlib import figure

W, H = w(1), 3.06
BH = 0.82
COLS = [(0.02, 1.52), (1.76, 3.52), (3.76, W - 0.02)]


def wards(c, x, y):
    c.path([(x - 0.55, y + 0.02), (x - 0.35, y - 0.02), (x - 0.10, y + 0.24), (x + 0.06, y + 0.20), (x + 0.16, y - 0.08)], color="accent", width=1.6)
    c.path([(x - 0.55, y - 0.04), (x - 0.35, y + 0.02), (x - 0.10, y - 0.08), (x + 0.06, y - 0.06), (x + 0.16, y - 0.11)], color="ink", width=1.6)
    basin(c, x + 0.42, y - 0.08, 0.36, 0.12)


def cousins(c, x, y):
    microbe(c, x - 0.30, y + 0.02, 12, 0.46, 0.20, PALE)
    microbe(c, x + 0.30, y + 0.02, 12, 0.46, 0.20, PALE)
    c.circle((x + 0.36, y + 0.035), 0.05, fill=RED, color="ink", width=0.7)


def steps(c, x, y):
    for k in range(5):
        c.circle((x - 0.48 + 0.24 * k, y - 0.08 + 0.055 * k), 0.075, fill=RED if k == 4 else PALE, color="ink", width=0.8)


def two(c, x, y):
    microbe(c, x - 0.42, y + 0.02, 30, 0.34, 0.14)
    for u, v in ((-0.16, 0.12), (-0.12, -0.06)):
        c.polygon([(x + u, y + v), (x + u + 0.09, y + v + 0.02), (x + u + 0.03, y + v + 0.09)], fill=RED, color="ink", width=0.6)
    for u, a in ((0.20, 0), (0.48, 0)):
        antibody(c, x + u, y - 0.10, a, 0.24, "ink")


def roads(c, x, y):
    person(c, x - 0.50, y - 0.16, 0.42)
    person(c, x + 0.50, y - 0.16, 0.42)
    c.path([(x - 0.36, y), (x + 0.36, y)], color="ink", width=1.4, dash="dashed")
    bar(c, x, y, 0.26)


def many(c, x, y):
    for i in range(12):
        for j in range(4):
            c.circle((x - 0.55 + 0.10 * i, y - 0.13 + 0.10 * j), 0.028, fill=RED if (i, j) == (8, 2) else GREY, color=None)


@figure("b1-14-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. A cause: 1 two wards. Who, and what: 2 cousins, 3 five steps, 4 two kinds of harm. Between people: 5 roads and blocks, "
            "6 the many. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("A cause", [("1  two wards", wards)]),
              ("Who, and what", [("2  cousins", cousins), ("3  five steps", steps), ("4  two kinds of harm", two)]),
              ("Between people", [("5  roads and blocks", roads), ("6  the many", many)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, items) in zip(COLS, groups, strict=True):
        n = len(items)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(items):
            y = mid + (n - 1) * 0.45 - 0.90 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.28, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
