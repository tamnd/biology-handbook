"""F12, Chapter 14, fig:f12-14-chapter-map (index.md). Map of the chapter: three groups of two boxes."""

from _f12_14 import PALE, around, card, coin, head, leaflet, lens, pawn, put, say, strip, vial, w
from bhb.figlib import figure

W, H, BH = w(1), 2.60, 1.02
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def a_card(c, x, y):
    card(c, put(x - 0.25, y - 0.29, 0.72))


def a_tablet(c, x, y):
    strip(c, put(x - 0.52, y - 0.21, 1.0))


def a_trial(c, x, y):
    coin(c, x, y, 0.20)
    for k in (-1, 1):
        vial(c, x + 0.46 * k, y - 0.26, 0.54)


def a_hundred(c, x, y):
    for i in range(16):
        k = {2: "ink", 11: "accent"}.get(i, PALE)
        pawn(c, x + 0.15 * (i % 8 - 3.5), y + 0.03 - 0.30 * (i // 8), 0.23, fill=k, color="muted" if k == PALE else "ink")


def a_leaflet(c, x, y):
    leaflet(c, put(x - 0.42, y - 0.30, 0.66), lines=8)
    lens(c, x + 0.16, y + 0.05, 0.17)
    c.circle((x + 0.16, y + 0.05), 0.035, fill="accent", color=None)


def a_ring(c, x, y):
    around(c, x, y, 0.64, 0.24, 0.20, 0.36, -0.20)


@figure("f12-14-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. In the body: 1 a card, 2 a tablet. The test: 3 a fair trial, 4 one hundred people. "
            "With everybody: 5 the rare harm, 6 the many around the few. Arrows lead from group to group. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("In the body", [("1  a card", a_card), ("2  a tablet", a_tablet)]),
              ("The test", [("3  a fair trial", a_trial), ("4  one hundred people", a_hundred)]),
              ("With everybody", [("5  the rare harm", a_leaflet), ("6  many around few", a_ring)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.565 - 1.13 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.14)
            say(c, (x0 + x1) / 2, y - 0.37, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
