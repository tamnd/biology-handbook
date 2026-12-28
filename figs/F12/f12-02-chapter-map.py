"""F12, Chapter 2, fig:f12-02-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _f12_02 import BROWN, FLESH, GREEN, RIPE, apple_half, banana, beads, bottle, clock, enzyme, head, knife, lemon_half, put, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.72), (1.94, 3.42), (3.64, W - 0.02)]


def cut(c, x, y):
    apple_half(c, put(x - 0.24, y - 0.02, 0.52), tint("accent", 0.55), 0.8)
    knife(c, put(x + 0.36, y - 0.02, 0.58, 62), 0.8)


def small(c, x, y):
    enzyme(c, put(x - 0.22, y - 0.02, 0.20), 0.9)
    beads(c, [(x + 0.14, y + 0.12), (x + 0.26, y + 0.08), (x + 0.38, y + 0.14)], 0.05, k=0.8)
    beads(c, [(x + 0.18, y - 0.12), (x + 0.30, y - 0.08), (x + 0.42, y - 0.13)], 0.05, k=0.8)


def slow(c, x, y):
    lemon_half(c, put(x - 0.26, y, 0.42), 0.8)
    apple_half(c, put(x + 0.28, y - 0.02, 0.50), FLESH, 0.8)


def fruit(c, x, y):
    banana(c, put(x - 0.32, y, 0.60), RIPE, 0.8)
    banana(c, put(x + 0.34, y, 0.60), GREEN, 0.8)


def oil(c, x, y):
    bottle(c, put(x, y - 0.24, 0.48), 0.8, 0.45)


def safe(c, x, y):
    clock(c, x - 0.28, y, 0.21, 0.8)
    apple_half(c, put(x + 0.28, y - 0.02, 0.50), BROWN, 0.8)


@figure("f12-02-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The apple: 1 a cut apple, 2 small helpers, 3 four ways to slow it. The neighbours: 4 banana, 5 old fat. "
            "The verdict: 6 brown, but safe? Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The apple", [("1  a cut apple", cut), ("2  small helpers", small), ("3  four ways to slow it", slow)]),
              ("The neighbours", [("4  banana", fruit), ("5  old fat", oil)]),
              ("The verdict", [("6  brown, but safe?", safe)])]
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
