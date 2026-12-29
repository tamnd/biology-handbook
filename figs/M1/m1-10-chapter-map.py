"""M1, Chapter 10, fig:m1-10-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _m1_10 import GREY, SUB, crystal, head, lobes, ring, route, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.88, 3.44), (3.66, W - 0.02)]


def crystals(c, x, y):
    crystal(c, x - 0.30, y - 0.01, 0.17, 12)
    crystal(c, x + 0.06, y + 0.05, 0.19, -14)
    crystal(c, x + 0.42, y - 0.03, 0.16, 30)


def clock(c, x, y):
    c.arrow((x - 0.62, y - 0.10), (x + 0.68, y - 0.10), width=1.0)
    c.circle((x + 0.46, y - 0.10), 0.05, fill="white", color="ink", width=1.0)
    c.circle((x - 0.40, y - 0.10), 0.05, fill="protein", color="protein")
    c.spline([(x + 0.40, y - 0.02), (x + 0.02, y + 0.16), (x - 0.34, y - 0.01)], color="protein", width=1.2, arrow="->")


def ends(c, x, y):
    for s in (1, -1):
        c.arrow((x - 0.34 * s, y + 0.055 * s), (x + 0.34 * s, y + 0.055 * s), width=1.3)
    c.circle((x - 0.54, y), 0.10, fill=SUB, color="series1", width=1.0)
    c.polygon([(x + 0.44, y - 0.09), (x + 0.62, y - 0.09), (x + 0.62, y + 0.09), (x + 0.44, y + 0.09)], fill=SUB, color="series1", width=1.0)


def closing(c, x, y):
    lobes(c, x - 0.12, y - 0.05, 0.32, 20)
    ring(c, x + 0.34, y - 0.02, 0.07)


def hill(c, x, y):
    route(c, [(x - 0.62, y - 0.14), (x - 0.46, y - 0.14), (x, y + 0.20), (x + 0.46, y - 0.16), (x + 0.62, y - 0.16)], GREY, 1.1)
    route(c, [(x - 0.62, y - 0.14), (x - 0.46, y - 0.14), (x, y + 0.02), (x + 0.46, y - 0.16), (x + 0.62, y - 0.16)], "protein", 1.5)


def warm(c, x, y):
    c.polygon([(x - 0.045, y - 0.10), (x + 0.045, y - 0.10), (x + 0.045, y + 0.18), (x - 0.045, y + 0.18)], fill="white", color="ink", width=0.9)
    c.circle((x, y - 0.13), 0.075, fill=tint("energy", 0.45), color="ink", width=0.9)
    c.path([(x, y - 0.10), (x, y + 0.08)], color="energy", width=2.0)
    lobes(c, x - 0.46, y, 0.26, 10)
    c.spline([(x + 0.24, y - 0.12), (x + 0.36, y + 0.12), (x + 0.44, y - 0.06), (x + 0.54, y + 0.10), (x + 0.60, y - 0.12), (x + 0.72, y + 0.04)], color="protein", width=1.6)


def field(c, x, y):
    c.path([(x - 0.62, y - 0.10), (x + 0.62, y - 0.10)], color="ink", width=1.0)
    for k in range(5):
        u = x - 0.46 + 0.23 * k
        c.path([(u, y - 0.10), (u, y + 0.10)], color="plastid", width=1.1)
        for s in (1, -1):
            c.spline([(u, y), (u + s * 0.05, y + 0.08), (u + s * 0.09, y + 0.15)], color="plastid", width=1.2)
    for k in range(6):
        c.circle((x - 0.57 + 0.23 * k, y - 0.16), 0.02, fill="ink", color=None)


@figure("m1-10-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. What it does: 1 a crystal, 2 the time, 3 the equilibrium. How it works: 4 its substrate, 5 the "
            "hilltop. Outside the tube: 6 heat and acid, 7 across scales. Arrows lead from the first group to the second and from the second to the "
            "third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("What it does", [("1  a crystal", crystals), ("2  the time", clock), ("3  the equilibrium", ends)]),
              ("How it works", [("4  its substrate", closing), ("5  the hilltop", hill)]),
              ("Outside the tube", [("6  heat and acid", warm), ("7  across scales", field)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
