"""B1, Chapter 10, fig:b1-10-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _b1_10 import GREY, MID, PALE, armed, head, nucleated, oval, rod, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.20
BH = 0.86
COLS = [(0.02, 1.66), (1.88, 3.42), (3.64, W - 0.02)]


def rods(c, x, y):
    rod(c, x - 0.34, y, 0.52, 0.17, 25, fill=MID)
    rod(c, x + 0.34, y, 0.58, 0.085, 25, bend=0.06, fill=MID)


def tree(c, x, y):
    """Three groups of four tips."""
    c.segment((x - 0.62, y), (x - 0.50, y), width=1.1)
    c.segment((x - 0.50, y + 0.18), (x - 0.50, y - 0.09), width=1.1)
    c.segment((x - 0.50, y - 0.09), (x - 0.30, y - 0.09), width=1.1)
    c.segment((x - 0.30, y), (x - 0.30, y - 0.18), width=1.1)
    for a, u in ((0.18, -0.10), (0.0, -0.10), (-0.18, 0.12)):
        c.segment((x - (0.50 if a > 0 else 0.30), y + a), (x + u, y + a), width=1.1)
        c.segment((x + u, y + a - 0.06), (x + u, y + a + 0.06), width=1.1)
        for k in range(4):
            v = y + a - 0.06 + 0.04 * k
            c.segment((x + u, v), (x + u + (0.30, 0.38, 0.33, 0.27)[k], v), width=1.1)


def archaea(c, x, y):
    rod(c, x - 0.42, y, 0.42, 0.10, 60, fill=PALE)
    c.polygon([(x - 0.13, y - 0.12), (x + 0.10, y - 0.13), (x + 0.13, y + 0.10), (x - 0.11, y + 0.13)], fill=PALE, color="ink", width=0.8)
    armed(c, x + 0.44, y, 0.36)


def card(c, x, y):
    c.rounded_rect(x - 0.52, y - 0.19, x + 0.52, y + 0.21, 0.03, fill="white", color="ink", width=0.9)
    c.segment((x - 0.42, y + 0.10), (x + 0.10, y + 0.10), color="ink", width=2.0)
    for v, u in ((0.0, 0.30), (-0.09, 0.18)):
        c.segment((x - 0.42, y + v), (x + u, y + v), color=GREY, width=1.2)
    rod(c, x + 0.34, y + 0.08, 0.20, 0.07, 45, fill=MID, width=0.6)


def sequence(c, x, y):
    c.polygon(oval(x - 0.40, y, 0.17), fill=tint("muted", 0.88), color="ink", width=0.9)
    for u, v, a in ((-0.05, 0.05, 30), (0.06, 0.03, 100), (-0.01, -0.08, 160)):
        rod(c, x - 0.40 + u, y + v, 0.11, 0.045, a, fill=MID, width=0.4)
    c.arrow((x - 0.18, y), (x + 0.08, y), width=1.2)
    for k, s in enumerate((0.30, 0.36, 0.25)):
        c.segment((x + 0.18, y + 0.10 - 0.10 * k), (x + 0.18 + s, y + 0.10 - 0.10 * k), color="accent", width=2.2)


def join(c, x, y):
    armed(c, x - 0.42, y, 0.36)
    nucleated(c, x + 0.40, y, 0.38)
    c.path([(x - 0.18, y), (x + 0.16, y)], color="ink", width=1.4, dash="dashed")
    say(c, x - 0.01, y + 0.11, "?")


@figure("b1-10-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. A tree from letters: 1 two rods, 2 a tree of twelve. Kinds and names: 3 archaea, 4 names and rules. Beyond the dish: 5 life "
            "from sequence, 6 two or three. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("A tree from letters", [("1  two rods", rods), ("2  a tree of twelve", tree)]), ("Kinds and names", [("3  archaea", archaea), ("4  names and rules", card)]),
              ("Beyond the dish", [("5  life from sequence", sequence), ("6  two or three", join)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        x = (x0 + x1) / 2
        head(c, x, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, x, y + 0.12)
            say(c, x, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
