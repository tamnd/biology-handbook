"""B1, Chapter 15, fig:b1-15-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _b1_15 import AGAR, FAINT, GREEN, LAWN, PALE, crowd, dish, head, rod, say, syringe, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
BH, STEP = 0.96, 1.04
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def mould(c, x, y):
    dish(c, x, y, 0.29, fill=AGAR)
    c.polygon(sh.blob(0.12, 0.115, rough=0.04, rs=sh.rng("map", 1), n=50) + (x - 0.09, y + 0.05), fill="white", color="muted", width=0.5)
    c.circle((x - 0.09, y + 0.05), 0.075, fill=GREEN, color=None)
    for a, b in ((0.10, -0.12), (0.17, 0.02), (0.03, -0.19), (0.16, 0.13), (-0.10, -0.17)):
        c.circle((x + a, y + b), 0.028, fill="muted", color=None)


def target(c, x, y):
    c.polygon(rod(x, y, 1.0, 0.40), fill=FAINT, color="ink", width=1.3)
    for r in (0.13, 0.07):
        c.circle((x + 0.10, y), r, color="accent", width=1.2)
    c.circle((x + 0.10, y), 0.022, fill="accent", color=None)


def ring(c, x, y):
    c.rounded_rect(x - 0.52, y - 0.27, x + 0.52, y + 0.27, 0.05, fill=LAWN, color="ink", width=0.8)
    c.circle((x, y), 0.22, fill="white", color=None)
    c.circle((x, y), 0.07, fill="white", color="ink", width=0.9)


def sorted_out(c, x, y):
    crowd(c, x - 0.40, y, 0.27, 16, 2, 3, size=0.030)
    crowd(c, x + 0.40, y, 0.27, 0, 14, 5, size=0.030)
    c.arrow((x - 0.10, y), (x + 0.10, y), color="ink", width=1.2)


def memory(c, x, y):
    s = [(x + a, y + b) for a, b in ((0.10, 0.20), (0.30, 0.27), (0.50, 0.20), (0.48, -0.06), (0.30, -0.26), (0.12, -0.06))]
    c.polygon(s, fill=PALE, color="ink", width=1.1)
    syringe(c, x - 0.28, y, long=0.74, angle=35)


def dots(c, x, y):
    for i in range(12):
        for j in range(5):
            p = (x - 0.495 + 0.09 * i, y + 0.18 - 0.09 * j)
            k = 12 * j + i
            if k == 0:
                c.circle(p, 0.031, fill="accent", color=None)
            elif k in (14, 27, 45):
                for s in (-1, 1):
                    c.segment((p[0] - 0.03, p[1] - 0.03 * s), (p[0] + 0.03, p[1] + 0.03 * s), color="ink", width=1.0)
            else:
                c.circle(p, 0.028, fill=PALE, color=None)


@figure("b1-15-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes. In the first column, under the heading The medicine, stand box 1 with a mould in a dish, box 2 with a cell and a target on it, "
            "and box 3 with a paper disc in a clear ring. In the second column, under The bacteria, stands box 4 with a few dark cells among pale ones. In the third column, "
            "under The people, stand box 5 with a syringe and a shield, and box 6 with rows of dots, some of them marked. Arrows lead from the first column to the second "
            "and from the second to the third.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The medicine", [("1  a mould", mould), ("2  the target", target), ("3  a ring", ring)]),
              ("The bacteria", [("4  selection", sorted_out)]),
              ("The people", [("5  a memory", memory), ("6  a test result", dots)])]
    mid = (H - 0.26) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * STEP / 2 - STEP * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.35, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
