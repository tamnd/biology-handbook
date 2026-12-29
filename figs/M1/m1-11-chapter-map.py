"""M1, Chapter 11, fig:m1-11-chapter-map (index.md). Eight sections in three groups, with a small picture for each."""

from _m1_11 import GREY, PLUM, bar, enzyme, head, say, sucrose, w
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.60), (1.86, 3.44), (3.70, W - 0.02)]


def axes(c, x, y):
    c.path([(x - 0.40, y + 0.24), (x - 0.40, y - 0.18), (x + 0.44, y - 0.18)], color="ink", width=0.9)


def level(c, x, y, **kw):
    c.path([(x - 0.40 + 0.80 * t / 30, y - 0.18 + 0.40 * (t / 30) / (0.18 + t / 30)) for t in range(31)], **{"color": "protein", "width": 1.5, **kw})


def first(c, x, y):
    axes(c, x, y)
    c.path([(x - 0.40 + 0.80 * t / 30, y - 0.18 + 0.36 * (1 - 2.718 ** (-2.4 * t / 30))) for t in range(31)], color="series1", width=1.5)
    c.path([(x - 0.40, y - 0.18), (x + 0.02, y + 0.24)], color="ink", width=1.0, dash="dashed")


def flat(c, x, y):
    axes(c, x, y)
    level(c, x, y)


def sink(c, x, y):
    c.path([(x - 0.34, y + 0.12), (x - 0.34, y - 0.10), (x - 0.06, y - 0.10), (x - 0.06, y - 0.18)], color="ink", width=1.2)
    c.path([(x + 0.34, y + 0.12), (x + 0.34, y - 0.10), (x + 0.06, y - 0.10), (x + 0.06, y - 0.18)], color="ink", width=1.2)
    c.polygon([(x - 0.33, y - 0.09), (x + 0.33, y - 0.09), (x + 0.33, y + 0.04), (x - 0.33, y + 0.04)], fill="water", color=None)
    c.arrow((x, y + 0.28), (x, y + 0.08), color="water", width=1.6)
    c.arrow((x, y - 0.08), (x, y - 0.26), color="water", width=1.6)


def half(c, x, y):
    axes(c, x, y)
    level(c, x, y)
    u = x - 0.40 + 0.80 * 0.18
    c.path([(x - 0.40, y + 0.02), (u, y + 0.02), (u, y - 0.18)], color="ink", width=0.9, dash="dashed")
    c.circle((u, y + 0.02), 0.032, fill="ink", color="ink")


def one(c, x, y):
    enzyme(c, x, y - 0.02, 0.20, 0.125, 0.10)
    sucrose(c, x, y + 0.115, 0.42)
    c.spline([(x + 0.27, y + 0.12), (x + 0.36, y - 0.04), (x + 0.27, y - 0.18)], color="ink", width=1.2, arrow="->")
    c.spline([(x - 0.27, y - 0.18), (x - 0.36, y - 0.04), (x - 0.27, y + 0.12)], color="ink", width=1.2, arrow="->")


def fit(c, x, y):
    axes(c, x, y)
    level(c, x, y, width=1.2)
    for t in (0.10, 0.28, 0.55, 0.90):
        u, v = x - 0.40 + 0.80 * t, y - 0.18 + 0.40 * t / (0.18 + t)
        bar(c, u, v - 0.05, v + 0.05, 0.02, width=0.8)
        c.circle((u, v), 0.028, fill="series1", color="series1")


def ends(c, x, y):
    axes(c, x, y)
    level(c, x, y, color=GREY, width=1.0)
    c.path([(x - 0.40 + 0.80 * t / 30, y - 0.18 + 0.40 * (t / 30) / (0.18 + t / 30 + 0.6 * (t / 30) ** 3)) for t in range(31)], color="series2", width=1.6)


def scales(c, x, y):
    for r, u in ((0.05, -0.50), (0.09, -0.27), (0.14, 0.05), (0.20, 0.48)):
        c.circle((x + u - 0.06, y), r, fill=PLUM, color="protein", width=1.0)


@figure("m1-11-chapter-map", size=(W, H), aspect="equal",
        alt="A map with eight numbered boxes in three groups. In the flask: 1 a first rate, 2 levelling off. The law: 3 the steady state, 4 half and top speed, "
            "5 one enzyme. Using it: 6 fit a table, 7 where it ends, 8 across scales. Arrows lead from the first group to the second and from the second to "
            "the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("In the flask", [("1  a first rate", first), ("2  levelling off", flat)]),
              ("The law", [("3  the steady state", sink), ("4  half and top speed", half), ("5  one enzyme", one)]),
              ("Using it", [("6  fit a table", fit), ("7  where it ends", ends), ("8  across scales", scales)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.11)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
