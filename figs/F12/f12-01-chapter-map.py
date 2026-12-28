"""F12, Chapter 1, fig:f12-01-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _f12_01 import CRUMB, FAINT, GREEN, bowl, chain, head, jar, leaves, oval, rod, say, slice_, under, view, w, yeast
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.86, 3.50), (3.74, W - 0.02)]


def holes(c, x, y):
    slice_(c, x - 0.30, y - 0.22, 0.52, 0.46, 0.8)
    yeast(c, x + 0.36, y - 0.03, 0.15)


def oven(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.21, x + 0.42, y + 0.25, 0.04, color="ink", width=1.2, fill="white")
    c.path([(x - 0.34, y + 0.17), (x + 0.34, y + 0.17)], color="accent", width=1.8)
    c.path([(x - 0.34, y - 0.14), (x + 0.34, y - 0.14)], color="accent", width=1.8)
    slice_(c, x, y - 0.11, 0.42, 0.24, 0.5)


def home(c, x, y):
    jar(c, x - 0.32, y - 0.22, 0.34, 0.46, 0.62, CRUMB, 0.8)
    view(c, x + 0.30, y + 0.01, 0.23)
    yeast(c, x + 0.26, y + 0.04, 0.075, k=0.7)
    for u, v, a in ((0.17, -0.10, 30), (0.32, -0.13, -20), (0.43, 0.0, 80), (0.15, 0.10, 60), (0.41, 0.13, -40)):
        rod(c, x + u, y + v, 0.075, a)


def milk(c, x, y):
    c.polygon(under(x - 0.24, y + 0.10, 0.50, 0.26), fill=FAINT, color=None)
    c.path([(x - 0.48, y + 0.10), (x, y + 0.10)], color="ink", width=0.8)
    bowl(c, x - 0.24, y + 0.16, 0.56, 0.34, 0.8)
    chain(c, x + 0.36, y, 5, 0.045, 25, bow=0.6)


def pickles(c, x, y):
    jar(c, x - 0.28, y - 0.22, 0.38, 0.48, 0.74, FAINT, 0.8)
    leaves(c, x - 0.28, y - 0.22, 0.38, 0.48, GREEN, 0.7)
    for u, v, a in ((0.20, 0.08, 20), (0.40, 0.10, -50), (0.28, -0.08, 70), (0.46, -0.10, 10)):
        rod(c, x + u, y + v, 0.14, a)


def found(c, x, y):
    c.polygon(oval(x - 0.06, y + 0.04, 0.20), fill="white", color="ink", width=1.6)
    c.path([(x + 0.085, y - 0.10), (x + 0.30, y - 0.24)], color="ink", width=3.0)
    yeast(c, x - 0.08, y + 0.03, 0.09, k=0.7)


@figure("f12-01-chapter-map", size=(W, H), aspect="equal",
        alt="Six numbered boxes in three groups, each with a small picture. Bread: 1 who makes the holes, 2 a net and an oven, 3 a shared home. Milk and jars: "
            "4 milk that sets, 5 salt, acid and no air. How we know: 6 how we found out. Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Bread", [("1  who makes the holes", holes), ("2  a net and an oven", oven), ("3  a shared home", home)]),
              ("Milk and jars", [("4  milk that sets", milk), ("5  salt, acid and no air", pickles)]),
              ("How we know", [("6  how we found out", found)])]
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
