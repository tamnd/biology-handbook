"""A1, Chapter 6, fig:a1-06-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _a1_06 import GREY, PALE, flatworm, head, line, oval, put, ribbonworm, rotifer, say, w
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.60), (1.86, 3.42), (3.68, W - 0.02)]


def glide(c, x, y):
    flatworm(c, x - 0.12, y + 0.02, 0.84)
    c.arrow((x + 0.38, y + 0.02), (x + 0.66, y + 0.02), color="accent", width=1.3)


def slab(c, x, y):
    c.polygon([(x - 0.48, y - 0.09), (x + 0.48, y - 0.09), (x + 0.48, y + 0.09), (x - 0.48, y + 0.09)], fill=PALE, color="ink", width=0.8)
    for u in (-0.3, 0.0, 0.3):
        for m in (1, -1):
            c.arrow((x + u, y + m * 0.24), (x + u, y + m * 0.03), color="accent", width=1.1)


def plot(c, x, y):
    c.path([(x - 0.48, y + 0.25), (x - 0.48, y - 0.19), (x + 0.50, y - 0.19)], color="ink", width=0.9)
    c.segment((x - 0.44, y + 0.18), (x + 0.48, y + 0.18), color="accent", width=1.3, dash="dashed")
    for u, v in ((-0.38, -0.14), (-0.30, -0.12), (-0.20, -0.09), (-0.10, -0.07), (0.0, -0.02), (0.10, 0.0), (0.20, 0.03), (0.31, 0.02), (0.41, 0.045)):
        c.circle((x + u, y + v), 0.022, fill="ink", color=None, n=20)


def one(c, x, y):
    flatworm(c, x, y, 0.96, color=PALE, edge="ink", width=0.8, eyes=False)
    c.circle(put(x, y, 0.96)([(-0.33, 0)])[0], 0.045, fill="accent", color=None, n=30)


def hunter(c, x, y):
    ribbonworm(c, x, y + 0.02, 1.25, tube="accent")


def small(c, x, y):
    rotifer(c, x, y - 0.02, 0.48, color=GREY)
    c.circle((x + 0.42, y + 0.02), 0.09, fill="accent", color=None, n=40)


def forked(c, x, y):
    c.path([(x - 0.44, y), (x - 0.20, y), (x - 0.20, y + 0.16), (x + 0.40, y + 0.16)], color="ink", width=1.1)
    c.path([(x - 0.20, y), (x - 0.20, y - 0.16), (x + 0.40, y - 0.16)], color="ink", width=1.1)
    for v in (0.16, -0.16):
        line(c, (x + 0.02, y), (x + 0.10, y + v * 0.45), (x + 0.12, y + v * 0.92), color="accent", width=1.3, dash="dashed")
    c.polygon(oval(x + 0.0, y, 0.075, n=30), fill="white", color="accent", width=1.1)
    c.text((x + 0.0, y), "?", color="accent")


@figure("a1-06-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Thin: 1 a gliding worm, 2 how thin, 3 a test. Whole again: 4 one cell. Others: 5 guests and hunters, 6 a tenth "
            "of a millimetre, 7 two addresses. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Thin", [("1  a gliding worm", glide), ("2  how thin", slab), ("3  a test", plot)]),
              ("Whole again", [("4  one cell", one)]),
              ("Others", [("5  guests, hunters", hunter), ("6  a tenth of a mm", small), ("7  two addresses", forked)])]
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
