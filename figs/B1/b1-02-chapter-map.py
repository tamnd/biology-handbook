"""B1, Chapter 2, fig:b1-02-chapter-map (index.md). Five sections in three groups, with a small picture for each."""

from _b1_02 import CLOUDY, FAINT, PALE, SWAN, flask, head, line, say, w
from bhb.figlib import MAIN, figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.60
BH = 1.04
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def pan(c, x, y):
    c.polygon([(x - 0.34, y - 0.02), (x + 0.34, y - 0.02), (x + 0.32, y - 0.24), (x - 0.32, y - 0.24)], fill=CLOUDY, color=None)
    c.path([(x - 0.36, y + 0.12), (x - 0.33, y - 0.24), (x + 0.33, y - 0.24), (x + 0.36, y + 0.12)], color="ink", width=1.1)
    c.path([(x + 0.355, y + 0.06), (x + 0.68, y + 0.10)], color="ink", width=2.4)
    for k in (-0.16, 0.0, 0.16):
        line(c, (x + k, y + 0.10), (x + k + 0.04, y + 0.16), (x + k - 0.01, y + 0.22), (x + k + 0.03, y + 0.28), color="muted", width=0.9)


def swan(c, x, y):
    flask(c, x - 0.16, y - 0.06, 0.19, neck=SWAN, width=0.9)


def potato(c, x, y):
    skin = sh.blob(0.46, 0.29, rough=0.05, rs=sh.rng("potato", 2), n=80)
    c.polygon(skin + (x, y), fill=PALE, color="ink", width=0.9)
    c.polygon(sh.offset(skin, -0.04) + (x, y), fill="white", color="muted", width=0.6)
    for a, b, r, f in ((-0.20, 0.04, 0.075, "accent"), (0.05, -0.10, 0.065, "ink"), (0.21, 0.07, 0.070, FAINT)):
        c.circle((x + a, y + b), r, fill=f, color="ink", width=0.7)


def chain(c, x, y):
    for k in range(4):
        ring = sh.blob(0.17, 0.115, rough=0, n=60, power=2.6)
        c.shapes([ring + (x - 0.39 + 0.26 * k, y), sh.offset(ring, -0.04) + (x - 0.39 + 0.26 * k, y)], fill="accent" if k == 2 else "white", color="ink", width=0.8, layer=MAIN)


def broken(c, x, y):
    for k in (0, 1, 3):
        ring = sh.blob(0.17, 0.115, rough=0, n=60, power=2.6)
        c.shapes([ring + (x - 0.39 + 0.26 * k, y), sh.offset(ring, -0.04) + (x - 0.39 + 0.26 * k, y)], fill="white", color="ink", width=0.8, layer=MAIN)
    c.polygon(sh.blob(0.17, 0.115, rough=0, n=60, power=2.6) + (x + 0.13, y), color="muted", width=0.8, dash="dashed")


@figure("b1-02-chapter-map", size=(W, H), aspect="equal",
        alt="A map with five numbered boxes in three groups. Where from: 1 a pan of broth, 2 the swan neck. One kind: 3 a slice of potato. Which one: 4 the chain, "
            "5 missing links. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Where from", [("1  a pan of broth", pan), ("2  the swan neck", swan)]),
              ("One kind", [("3  a slice of potato", potato)]),
              ("Which one", [("4  the chain", chain), ("5  missing links", broken)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.57 - 1.14 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.38, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
