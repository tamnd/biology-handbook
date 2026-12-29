"""P1, Chapter 16, fig:p1-16-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _p1_16 import FLESH, LEAF, PALE, WOOD, ball, conifer, daisy, head, leaf, oval, say, w
from bhb.figlib import figure

W, H = w(1), 3.50
COLS = [(0.02, 1.70), (1.90, 3.52), (3.72, W - 0.02)]
MID = 1.62


def two_balls(c, x, y):
    for m, kind in ((-1, "cactus"), (1, "spurge")):
        ball(c, x + m * 0.39, y + 0.02, 0.33, kind, width=0.7)


def wax(c, x, y):
    for k in range(4):
        a = x - 0.60 + 0.30 * k
        c.rounded_rect(a, y - 0.24, a + 0.30, y + 0.10, 0.03, fill=LEAF, color="ink", width=0.8)
    c.path([(x - 0.62, y + 0.13), (x + 0.62, y + 0.13)], color="ink", width=2.6)
    for k in (-0.42, 0.0, 0.42):
        c.polygon(oval(x + k, y + 0.21, 0.09, 0.055), fill="water", color=None)


def small_tree(c, x, y):
    y -= 0.05
    c.path([(x - 0.62, y - 0.02), (x - 0.42, y - 0.02)], color="ink", width=1.4)
    c.path([(x - 0.42, y - 0.22), (x - 0.42, y + 0.17)], color="ink", width=1.4)
    c.path([(x - 0.42, y - 0.22), (x + 0.24, y - 0.22)], color="ink", width=1.4)
    c.path([(x - 0.42, y + 0.17), (x - 0.10, y + 0.17)], color="ink", width=1.4)
    c.path([(x - 0.10, y + 0.02), (x - 0.10, y + 0.30)], color="ink", width=1.4)
    for v in (0.02, 0.30):
        c.path([(x - 0.10, y + v), (x + 0.24, y + v)], color="ink", width=1.4)
    daisy(c, x + 0.40, y + 0.28, 0.11, width=0.4)
    conifer(c, x + 0.40, y - 0.10, 0.24, width=0.4)
    leaf(c, (x + 0.30, y - 0.24), 12, 0.26, 0.10, width=0.5)


def names(c, x, y):
    for k in range(3):
        a = x - 0.50 + 0.36 * k
        c.rounded_rect(a, y - 0.13 + 0.03 * k, a + 0.30, y + 0.13 + 0.03 * k, 0.02, fill="white", color="ink", width=0.7)
        for j in range(3):
            c.path([(a + 0.05, y + 0.07 - 0.07 * j + 0.03 * k), (a + 0.25 - 0.05 * (j % 2), y + 0.07 - 0.07 * j + 0.03 * k)], color="ink", width=0.7)


def many(c, x, y):
    daisy(c, x - 0.44, y + 0.01, 0.13, width=0.4)
    c.arrow((x - 0.26, y + 0.01), (x - 0.06, y + 0.01), color="ink", width=1.1)
    for i in range(3):
        for j in range(2):
            daisy(c, x + 0.10 + 0.19 * i, y - 0.075 + 0.17 * j, 0.082, n=5 + (i + j) % 3, width=0.35)


def records(c, x, y):
    for k, h in enumerate((0.07, 0.06, 0.08, 0.27, 0.09, 0.06, 0.05)):
        a = x - 0.49 + 0.14 * k
        c.polygon([(a, y - 0.14), (a + 0.10, y - 0.14), (a + 0.10, y - 0.14 + h), (a, y - 0.14 + h)], fill=PALE, color="ink", width=0.7)
    c.path([(x - 0.54, y - 0.14), (x + 0.54, y - 0.14)], color="ink", width=0.9)


def going(c, x, y):
    c.path([(x - 0.50, y - 0.13), (x + 0.50, y - 0.13)], color="ink", width=0.9)
    conifer(c, x - 0.28, y - 0.13, 0.30, width=0.5)
    c.polygon([(x + 0.18, y - 0.13), (x + 0.38, y - 0.13), (x + 0.35, y - 0.01), (x + 0.21, y - 0.01)], fill=WOOD, color="ink", width=0.7)
    c.polygon(oval(x + 0.28, y - 0.01, 0.07, 0.022), fill=FLESH, color="ink", width=0.6)


@figure("p1-16-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Alike: 1 a cactus that is a spurge. Onto land: 2 a skin of wax, 3 the tree. The many: 4 counting names, 5 why so "
            "many, 6 records of a plant, 7 plants that go. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Alike", 0.0, 1.10, [("1  a cactus that", "is a spurge", two_balls)]),
              ("Onto land", 1.12, 1.00, [("2  a skin of wax", "", wax), ("3  the tree", "", small_tree)]),
              ("The many", 0.80, 0.72, [("4  counting names", "", names), ("5  why so many", "", many), ("6  records of a plant", "", records), ("7  plants that go", "", going)])]
    for (x0, x1), (name, step, tall, boxes) in zip(COLS, groups, strict=True):
        x = (x0 + x1) / 2
        head(c, x, H - 0.12, name)
        for k, (words, more, icon) in enumerate(boxes):
            y = MID + step * ((len(boxes) - 1) / 2 - k)
            c.rounded_rect(x0, y - tall / 2, x1, y + tall / 2, 0.08, color="muted", width=0.8, fill="white")
            if more:
                icon(c, x, y + 0.18)
                say(c, x, y - 0.25, words)
                say(c, x, y - 0.42, more)
            else:
                icon(c, x, y + 0.13)
                say(c, x, y - tall / 2 + 0.13, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.02, MID), (b - 0.02, MID), color="ink", width=1.8)
