"""F12, Chapter 16, fig:f12-16-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _f12_16 import GREY, PENS, SHADE, balance, bracelet, chocolate, coin, folk, head, jar, pen, say, sheet, telephone, w
from bhb.figlib import figure
from bhb.figlib.bio import mouse

W, H = w(1), 2.60
BH = 1.02
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def pens(c, x, y):
    for k, p in enumerate(PENS):
        pen(c, x - 0.54 + 0.18 * k, y + 0.30, x - 0.54 + 0.18 * k, y - 0.27, p, 0.085)


def who(c, x, y):
    mouse(c, at=(x - 0.70, y - 0.27), long=0.42)
    for k in range(4):
        folk(c, x + 0.12 + 0.17 * k, y - 0.27, 0.42, SHADE, 0.8)


def weigh(c, x, y):
    (a, b), (d, e) = balance(c, x, y - 0.29, 0.66, 0.05, 0.9)
    folk(c, a, b - 0.02, 0.22, GREY, 0.7)
    folk(c, d, e - 0.02, 0.22, "white", 0.7)


def paid(c, x, y):
    for k in range(3):
        coin(c, x - 0.40, y - 0.18 + 0.055 * k, 0.17, 0.8)
    sheet(c, x + 0.10, y - 0.27, 0.36, 0.48, lines=5, k=0.8)
    sheet(c, x + 0.24, y - 0.20, 0.36, 0.48, lines=5, k=0.8)


def road(c, x, y):
    telephone(c, x - 0.56, y - 0.29, 0.32, 0.60, 0.8)
    c.arrow((x - 0.16, y), (x + 0.10, y), color="accent", width=1.6)
    sheet(c, x + 0.18, y - 0.29, 0.42, 0.60, lines=6, k=0.8)


def three(c, x, y):
    chocolate(c, lambda u, v: (x - 0.68 + 0.42 * u, y - 0.20 + 0.34 * v), cols=4, rows=3, k=0.7)
    jar(c, x + 0.02, y - 0.27, 0.56, 0.8)
    bracelet(c, x + 0.48, y - 0.08, 0.42, 0.8)


@figure("f12-16-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The pens: 1 seven questions, 2 who and how many. The weighing: 3 compared, and how big, 4 who paid, who repeated. The use: 5 from news to paper, "
            "6 three claims. Arrows lead from group to group. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The pens", [("1  seven questions", pens), ("2  who and how many", who)]),
              ("The weighing", [("3  compared, how big", weigh), ("4  paid, repeated", paid)]),
              ("The use", [("5  from news to paper", road), ("6  three claims", three)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.565 - 1.13 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8)
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.37, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
