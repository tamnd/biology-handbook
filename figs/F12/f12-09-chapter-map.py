"""F12, Chapter 9, fig:f12-09-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _f12_09 import GREY, LONG_NOSE, MID, PALE, RED, SHORT_NOSE, cut_head, dog, head, put, say, w
from bhb.figlib import figure

W, H = w(1), 2.36
BH = 0.92
COLS = [(0.02, 1.62), (1.86, 3.46), (3.70, W - 0.02)]


def three(c, x, y):
    dog(c, put(x - 0.53, y - 0.22, 0.29), "village", fill=GREY, k=0.6)
    dog(c, put(x + 0.10, y - 0.22, 0.31), "collie", fill=MID, k=0.6, white=True)
    dog(c, put(x + 0.56, y - 0.22, 0.14), "pom", fill=RED, k=0.5)


def behind(c, x, y):
    dog(c, put(x - 0.34, y - 0.22, 0.38), "wolf", fill=PALE, k=0.65)
    c.arrow((x + 0.16, y), (x + 0.34, y), width=1.2)
    dog(c, put(x + 0.54, y - 0.22, 0.22), "village", fill=RED, k=0.55)


def parents(c, x, y):
    for d, s, f in ((-0.56, 0.30, GREY), (-0.05, 0.22, RED)):
        dog(c, put(x + d, y - 0.22, s), "village", fill=f, k=0.6)
    c.arrow((x + 0.20, y - 0.06), (x + 0.36, y - 0.06), width=1.2)
    dog(c, put(x + 0.53, y - 0.22, 0.19), "village", fill=GREY, k=0.6)


def foxes(c, x, y):
    dog(c, put(x - 0.36, y - 0.22, 0.27), "fox", fill=GREY, k=0.65)
    dog(c, put(x + 0.38, y - 0.22, 0.27), "fox", fill=RED, k=0.65)


def tells(c, x, y):
    dog(c, put(x - 0.32, y - 0.24, 0.40), "collie", fill=MID, k=0.6, white=True)
    for i in range(100):
        a, b = x + 0.22 + 0.05 * (i % 10), y + 0.23 - 0.05 * (i // 10)
        c.polygon([(a, b), (a + 0.04, b), (a + 0.04, b - 0.04), (a, b - 0.04)], fill=RED if i < 9 else PALE, color=None)


def noses(c, x, y):
    cut_head(c, put(x - 0.62, y - 0.24, 0.27), **LONG_NOSE, k=0.55)
    cut_head(c, put(x + 0.20, y - 0.24, 0.27), **SHORT_NOSE, k=0.55)


@figure("f12-09-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Who: 1 three dogs, 2 the wolf behind. How: 3 choosing parents, 4 tame foxes. What comes of it: 5 what a breed "
            "tells, 6 short noses. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Who", [("1  three dogs", three), ("2  the wolf behind", behind)]),
              ("How", [("3  choosing parents", parents), ("4  tame foxes", foxes)]),
              ("What comes of it", [("5  what a breed tells", tells), ("6  short noses", noses)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.51 - 1.02 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.10)
            say(c, (x0 + x1) / 2, y - 0.33, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
