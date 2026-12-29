"""A2, Chapter 8, fig:a2-08-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _a2_08 import GREY, KIDNEY, PALE, ROSE, SHADE, cell, closed, cup, glucagon, glucose, head, insulin, organ, oval, say, thyroid, vessel, w
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]


def message(c, x, y):
    y -= 0.05
    vessel(c, [(x - 0.62, y - 0.06), (x - 0.2, y - 0.02), (x + 0.2, y - 0.08), (x + 0.62, y - 0.04)], 0.15)
    for u, v in ((-0.48, -0.04), (-0.26, -0.03), (-0.02, -0.06), (0.24, -0.07), (0.46, -0.05)):
        insulin(c, x + u, y + v, 0.03)
    cell(c, x - 0.30, y + 0.19, 0.10, seed=2)
    cell(c, x + 0.28, y + 0.15, 0.10, fill=ROSE, seed=3)


def glands(c, x, y):
    c.circle((x, y + 0.20), 0.075, fill=PALE, color="ink", width=0.8, n=32)
    c.polygon(closed([(x - 0.06, y + 0.12), (x + 0.06, y + 0.12), (x + 0.22, y + 0.05), (x + 0.30, y - 0.24), (x + 0.22, y - 0.25), (x + 0.15, y - 0.05), (x + 0.14, y - 0.27), (x - 0.14, y - 0.27), (x - 0.15, y - 0.05), (x - 0.22, y - 0.25), (x - 0.30, y - 0.24), (x - 0.22, y + 0.05)], 6), fill=PALE, color="ink", width=0.8)
    for u, v in ((0, 0.21), (0, 0.085), (-0.05, -0.05), (0.05, -0.05), (0.0, -0.10), (-0.05, -0.21), (0.05, -0.21)):
        c.circle((x + u, y + v), 0.022, fill="accent", color=None, n=16)


def sugar(c, x, y):
    glucose(c, x, y, 0.11)
    c.arrow((x + 0.30, y + 0.15), (x + 0.30, y - 0.15), color="ink", width=1.4)
    insulin(c, x + 0.48, y, 0.05)
    c.arrow((x - 0.30, y - 0.15), (x - 0.30, y + 0.15), color="ink", width=1.4)
    glucagon(c, x - 0.48, y, 0.07)


def loop(c, x, y):
    thyroid(c, x, y, 0.55)


def stress(c, x, y):
    organ(c, KIDNEY, x - 0.02, y - 0.06, 0.40, fill=PALE)
    c.polygon(closed([(x - 0.13, y + 0.10), (x - 0.02, y + 0.23), (x + 0.12, y + 0.12), (x + 0.02, y + 0.15)], 8), fill="accent", color="ink", width=0.8)


def few(c, x, y):
    cell(c, x, y, 0.22, fill=PALE, seed=5)
    for u, v in ((-0.42, 0.10), (-0.32, -0.16), (0.38, 0.14), (0.44, -0.10), (0.30, -0.02), (-0.50, -0.06)):
        insulin(c, x + u, y + v, 0.028)
    cup(c, x + 0.21, y + 0.10, 25, s=0.06, width=1.3)


@figure("a2-08-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The senders: 1 a message in the blood, 2 a map of the glands. The loops: 3 sugar, 4 thyroid, 5 "
            "stress. The amount: 6 how little is enough. Arrows lead from the first group to the second and from the second to the third. Each box holds a small "
            "picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The senders", [("1  a message", message), ("2  the glands", glands)]), ("The loops", [("3  sugar", sugar), ("4  the thyroid", loop), ("5  stress", stress)]), ("The amount", [("6  how little", few)])]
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
