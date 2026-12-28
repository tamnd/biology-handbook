"""F12, Chapter 15, fig:f12-15-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _f12_15 import DARK, FAINT, PALE, RED, SHADE, bust, card, envelope, head, house, limb, line, say, table_icon, w
from bhb.figlib import figure

W, H = w(1), 2.60
BH = 1.02
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def cards(c, x, y):
    for u, kind in ((-0.46, "wet"), (-0.18, "dry"), (0.18, "wet"), (0.46, "dry")):
        card(c, x + u, y, kind, 0.92)


def many(c, x, y):
    """Four people of different height beside a measuring rod."""
    c.segment((x - 0.68, y - 0.28), (x + 0.68, y - 0.28), color="ink", width=1.0)
    c.segment((x - 0.58, y - 0.28), (x - 0.58, y + 0.30), color="ink", width=1.4)
    for i in range(6):
        c.segment((x - 0.58, y - 0.23 + 0.10 * i), (x - 0.50, y - 0.23 + 0.10 * i), color="ink", width=0.8)
    for u, h, f in ((-0.28, 0.34, FAINT), (0.0, 0.42, RED), (0.28, 0.48, PALE), (0.55, 0.55, RED)):
        limb(c, [(x + u, y - 0.26), (x + u, y - 0.26 + 0.35 * h), (x + u, y - 0.26 + 0.70 * h)], 0.15, fill=f)
        c.circle((x + u, y - 0.28 + 0.88 * h), 0.075, fill="white", color="ink", width=0.9)


def eye(c, x, y):
    for m, fill in ((-1, SHADE), (1, DARK)):
        u = x + 0.36 * m
        c.spline([(u - 0.29, y), (u - 0.12, y + 0.13), (u + 0.08, y + 0.14), (u + 0.29, y), (u + 0.08, y - 0.13), (u - 0.12, y - 0.12), (u - 0.29, y)], color="ink", width=1.1, fill="white")
        c.circle((u, y), 0.115, fill=fill, color="ink", width=0.9)
        c.circle((u, y), 0.045, fill="ink", color=None)
        line(c, (u - 0.29, y + 0.13), (u - 0.05, y + 0.24), (u + 0.26, y + 0.15), width=1.8)


def table(c, x, y):
    table_icon(c, x - 0.24, y - 0.29, 0.50, 0.8)
    house(c, x + 0.48, y - 0.29, 0.42, True, 0.8)


def ages(c, x, y):
    bust(c, x - 0.42, y + 0.02, 0.36, hair="baby", shirt=SHADE, k=0.75)
    bust(c, x, y + 0.03, 0.40, hair="long", hue=DARK, shirt=SHADE, k=0.75)
    bust(c, x + 0.45, y + 0.03, 0.40, hair="bun", hue=PALE, shirt=SHADE, k=0.75, glasses=True)


def post(c, x, y):
    envelope(c, x, y, 0.54)


@figure("f12-15-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The cards: 1 one of two, 2 many cards. The mix: 3 school stories, 4 the shared table. The life: 5 ages and risks, 6 a letter by "
            "post. Arrows lead from group to group. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The cards", [("1  one of two", cards), ("2  many cards", many)]),
              ("The mix", [("3  school stories", eye), ("4  the shared table", table)]),
              ("The life", [("5  ages and risks", ages), ("6  a letter by post", post)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.565 - 1.13 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.37, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
