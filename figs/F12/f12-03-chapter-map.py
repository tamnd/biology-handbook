"""F12, Chapter 3, fig:f12-03-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _f12_03 import DARK, FAINT, GREY, board, box, chicken, dot, fridge, hand, head, nose, pot, put, say, tap, thermo, w, waves
from bhb.figlib import figure

W, H = w(1), 2.60
BH = 1.04
COLS = [(0.02, 1.62), (1.84, 3.42), (3.64, W - 0.02)]


def rice(c, x, y):
    pot(c, x, y - 0.27, 0.62, 0.36, k=0.9)


def sniff(c, x, y):
    nose(c, put(x + 0.18, y, 0.62), 0.9)
    waves(c, x - 0.26, y - 0.24, 0.24, 0.34, 3, 0.9)


def cold(c, x, y):
    fridge(c, x, y - 0.29, 0.42, 0.60, 0.8, 3)


def hot(c, x, y):
    pot(c, x - 0.12, y - 0.29, 0.50, 0.30, lid=False, k=0.9)
    thermo(c, x + 0.36, y - 0.29, 0.52, 0.72, 0.9)
    waves(c, x - 0.12, y + 0.06, 0.28, 0.20, 3, 0.9)


def hands(c, x, y):
    hand(c, put(x - 0.30, y - 0.01, 0.52), 0.8)
    for u, v in ((-0.34, -0.08), (-0.24, 0.02), (-0.38, 0.15), (-0.27, 0.19), (-0.20, 0.12)):
        dot(c, x + u, y + v, 0.022)
    board(c, x + 0.30, y - 0.18, 0.60, 0.8)
    chicken(c, put(x + 0.28, y - 0.18, 0.54), 0.8)


def keys(c, x, y):
    for i in range(5):
        u = x + (i - 2) * 0.235
        c.circle((u, y + 0.14), 0.075, fill=FAINT, color="ink", width=1.2)
        c.circle((u, y + 0.14), 0.028, fill="white", color="ink", width=0.7)
        c.path([(u, y + 0.065), (u, y - 0.25)], color="ink", width=2.0)
        for v in (-0.23, -0.14):
            c.path([(u, y + v), (u + 0.07, y + v)], color="ink", width=2.0)


@figure("f12-03-chapter-map", size=(W, H), aspect="equal",
        alt="Six numbered boxes in three groups, each with a small picture. The pot: 1 a pot of rice, 2 a nose is no test. Cold and hot: 3 what cold does, 4 what heat "
            "does. People: 5 hands and boards, 6 five keys, and when to get help. Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The pot", [("1  a pot of rice", rice), ("2  a nose is no test", sniff)]),
              ("Cold and hot", [("3  what cold does", cold), ("4  what heat does", hot)]),
              ("People", [("5  hands and boards", hands), ("6  five keys, and help", keys)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.565 - 1.13 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.38, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
