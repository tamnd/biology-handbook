"""M1, Chapter 1, fig:m1-01-chapter-map. The way through the chapter: six sections in three groups."""

from _m1_01 import COLOUR, head, math, np, oval, say, sugars, tint, w, Inch
from bhb.figlib import figure

W, H, BH = w(1), 3.12, 0.86
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]


def beads(p, x, y, n=9, r=0.075, wave=0.05):
    kinds = ["oily", "polar", "oily", "plus", "polar", "oily", "minus", "oily", "polar", "plus", "oily", "minus"]
    q = [(x + (k - (n - 1) / 2) * 2.1 * r, y + wave * math.sin(1.1 * k)) for k in range(n)]
    p.path(q, color="ink", width=0.9)
    for k, a in enumerate(q):
        p.circle(a, r, fill=COLOUR[kinds[k % 12]], color="ink", width=0.6)


def scale(p, x, y):
    """A balance: one ball against four weights with a dark dot, the irons."""
    p.path([(x - 0.42, y - 0.02), (x + 0.42, y - 0.02)], color="ink", width=1.2)
    p.polygon([(x, y - 0.02), (x - 0.08, y - 0.17), (x + 0.08, y - 0.17)], fill="white", color="ink", width=0.9)
    p.circle((x - 0.30, y + 0.12), 0.13, fill=tint("protein", 0.55), color="protein", width=0.9)
    for u, v in ((0.18, 0.05), (0.34, 0.05), (0.18, 0.18), (0.34, 0.18)):
        p.rounded_rect(x + u - 0.07, y + v - 0.055, x + u + 0.07, y + v + 0.06, 0.02, fill=tint("energy", 0.6), color="energy", width=0.8)


def size(p, x, y):
    p.circle((x, y + 0.03), 0.17, fill=tint("protein", 0.55), color="protein", width=0.9)
    p.path([(x - 0.17, y - 0.18), (x + 0.17, y - 0.18)], color="ink", width=1.0)
    for u in (-0.17, 0.17):
        p.path([(x + u, y - 0.22), (x + u, y - 0.14)], color="ink", width=1.0)


def grid(p, x, y):
    for k in range(8):
        u, v = x - 0.42 + 0.28 * (k % 4), y + 0.10 - 0.22 * (k // 4)
        p.rounded_rect(u - 0.11, v - 0.09, u + 0.11, v + 0.09, 0.03, fill=tint("protein", (0.35, 0.8, 0.6, 0.9, 0.75, 0.5, 0.9, 0.65)[k]), color="protein", width=0.8)


def cleft(p, x, y):
    t = np.radians(np.linspace(125, 415, 40))
    q = [(x + 0.27 * math.cos(a), y - 0.02 + 0.21 * math.sin(a)) for a in t]
    p.spline([*q, (x + 0.08, y + 0.05), (x - 0.07, y + 0.05)], fill=tint("protein", 0.55), color="protein", width=0.9, closed=True)
    sugars(p, [(x - 0.42 + 0.105 * k, y + 0.155 - (0.03 if k in (3, 4, 5) else 0)) for k in range(9)], r=0.045, width=1.0)


def crowd(p, x, y):
    p.polygon(oval(x, y - 0.01, 0.40, 0.20), fill=tint("energy", 0.85), color="energy", width=0.9)
    rs = np.random.RandomState(4)
    spots = []
    for _ in range(900):
        a = rs.uniform(-1, 1, 2) * (0.34, 0.15)
        if (a[0] / 0.35) ** 2 + (a[1] / 0.155) ** 2 < 1 and all(math.dist(a, b) > 0.062 for b in spots):
            spots.append(a)
    for a in spots:
        p.circle((x + a[0], y - 0.01 + a[1]), 0.026, fill=tint("protein", 0.4), color=None)


@figure("m1-01-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. What they are: 1 one kind of chain, 2 one mass, 3 size. What they do: 4 eight jobs, 5 shape and job. How many: "
            "6 counting in a cell. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    p = Inch(c, 1.0)
    groups = [("What they are", [("1  one kind of chain", beads), ("2  one mass", scale), ("3  size", size)]),
              ("What they do", [("4  eight jobs", grid), ("5  shape and job", cleft)]),
              ("How many", [("6  counting in a cell", crowd)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(p, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            p.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(p, (x0 + x1) / 2, y + 0.12)
            say(p, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
