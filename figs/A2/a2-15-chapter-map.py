"""A2, Chapter 15, fig:a2-15-chapter-map. Seven sections in three groups, each with a small picture."""

from _a2_15 import FAINT, MULLER, SHADE, WOLFF, alveolus, blastocyst, drop, egg, foetus, head, line, lungs, say, sperm, w
from bhb.figlib import figure

W, H = w(1), 3.12
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]


def start(c, x, y):
    for d in (-1, 1):
        c.circle((x + 0.17 * d, y + 0.06), 0.085, fill=SHADE, color="ink", width=0.8)
        line(c, (x + 0.33 * d, y + 0.18), (x + 0.31 * d, y - 0.02), (x + 0.15 * d, y - 0.17), color=WOLFF, width=1.6)
        line(c, (x + 0.43 * d, y + 0.18), (x + 0.41 * d, y - 0.04), (x + 0.22 * d, y - 0.22), color=MULLER, width=1.6)


def cells(c, x, y):
    egg(c, x + 0.27, y, 0.17)
    sperm(c, x - 0.12, y + 0.10, 0.52, 0)
    sperm(c, x - 0.19, y - 0.10, 0.52, 0)


def curves(c, x, y):
    c.path([(x - 0.52, y + 0.20), (x - 0.52, y - 0.19), (x + 0.52, y - 0.19)], color="muted", width=0.7)
    line(c, (x - 0.48, y - 0.12), (x - 0.18, y - 0.10), (x - 0.06, y + 0.20), (x + 0.04, y - 0.10), (x + 0.46, y - 0.13), color=WOLFF, width=1.4)
    line(c, (x - 0.48, y - 0.15), (x - 0.02, y - 0.13), (x + 0.24, y + 0.12), (x + 0.48, y - 0.10), color=MULLER, width=1.4)


def settle(c, x, y):
    c.polygon([(x - 0.55, y - 0.21), (x + 0.55, y - 0.21), (x + 0.55, y - 0.03), (x - 0.55, y - 0.03)], fill=SHADE, color="ink", width=0.8)
    blastocyst(c, x, y + 0.05, 0.17, turn=-90)


def two(c, x, y):
    c.circle((x, y), 0.25, fill="white", color="ink", width=1.0)
    foetus(c, x + 0.01, y, 0.42)


def breath(c, x, y):
    lungs(c, x, y - 0.03, 0.44)


def milk(c, x, y):
    alveolus(c, x - 0.17, y, 0.20, n=10)
    drop(c, x + 0.24, y, 0.27)


GROUPS = [("Two givers", [(1, start, "one start, two plans"), (2, cells, "sperm and eggs"), (3, curves, "four hormones")]),
          ("Two in one body", [(4, settle, "a cell settles"), (5, two, "room for two")]),
          ("Outside", [(6, breath, "the first breath"), (7, milk, "milk")])]


@figure("a2-15-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Two givers: 1 one start, two plans; 2 sperm and eggs; 3 four hormones. "
            "Two in one body: 4 a cell settles; 5 room for two. Outside: 6 the first breath; 7 milk. Arrows lead from the first group to the second and from the second to the third. "
            "Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, GROUPS):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        n = len(boxes)
        for k, (i, icon, words) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - 0.43, x1, y + 0.43, 0.07, fill=FAINT, color="ink", width=0.9)
            icon(c, (x0 + x1) / 2 + 0.05, y + 0.13)
            head(c, x0 + 0.13, y + 0.28, str(i))
            say(c, (x0 + x1) / 2, y - 0.30, words)
    for (_, a), (b, _) in zip(COLS, COLS[1:]):
        c.arrow((a + 0.02, mid), (b - 0.02, mid), color="accent", width=1.8)
