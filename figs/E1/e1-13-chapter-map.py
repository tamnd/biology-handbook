"""E1, Chapter 13, fig:e1-13-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _e1_13 import SHADE, line, ringed, say, scissors, w
from bhb.figlib import figure, tint

W, H = w(0.95), 3.12
BH = 0.86
COLS = [(0.02, 1.68), (2.00, 3.48), (3.80, W - 0.02)]


def small(c, x, y, xs=(-0.36, -0.12, 0.12, 0.36), top=0.22, slope=1.0, flip=1, width=1.1):
    """A small tree whose tips leave one by one."""
    last = xs[-1]
    nodes = [((a + last) / 2, top - slope * (last - a) / 2) for a in xs[:-1]]
    for a, n in zip(xs[:-1], nodes, strict=True):
        line(c, (x + flip * a, y + top), (x + flip * n[0], y + n[1]), color="ink", width=width)
    line(c, (x + flip * last, y + top), (x + flip * nodes[0][0], y + nodes[0][1]), color="ink", width=width)
    return [(x + flip * a, y + b) for a, b in nodes]


def nearest(c, x, y):
    ringed(c, small(c, x, y, slope=1.0)[-1], 0.05)


def turned(c, x, y):
    small(c, x - 0.38, y, xs=(-0.24, 0.0, 0.24), slope=1.05)
    small(c, x + 0.38, y, xs=(-0.24, 0.0, 0.24), slope=1.05, flip=-1)
    c.arrow((x - 0.10, y - 0.10), (x + 0.10, y - 0.10), color="accent", width=1.2)


def cut(c, x, y):
    c.rounded_rect(x + 0.03, y + 0.05, x + 0.45, y + 0.27, 0.08, color=None, width=0, fill=SHADE)
    small(c, x, y)
    scissors(c, x + 0.19, y + 0.02, 0.32, angle=150, color="accent")


def changes(c, x, y):
    n = small(c, x, y)
    (ax, ay), (bx, by) = n[0], n[1]
    m = ((ax + bx) / 2, (ay + by) / 2)
    c.circle(m, 0.045, fill="accent", color="accent", width=1.0)
    c.circle((x + 0.30, y + 0.16), 0.045, fill="white", color="accent", width=1.4)


def votes(c, x, y):
    c.rounded_rect(x + 0.055, y - 0.24, x + 0.235, y + 0.25, 0.04, color=None, width=0, fill=SHADE)
    for r, row in enumerate(("GATC", "GACC")):
        for k, ch in enumerate(row):
            hot = k == 2
            c.text((x - 0.435 + 0.29 * k, y + 0.12 - 0.23 * r), r"\strut " + ch, color="accent" if hot else "mutedtext")


def sure(c, x, y):
    for k, v in enumerate((0.86, 0.60, 0.24)):
        yy = y + 0.15 - 0.17 * k
        c.polygon([(x - 0.42, yy - 0.05), (x - 0.42 + v, yy - 0.05), (x - 0.42 + v, yy + 0.05), (x - 0.42, yy + 0.05)],
                  fill="accent" if k == 0 else tint("muted", 0.5), color=None, width=0)
    c.segment((x - 0.42, y - 0.27), (x - 0.42, y + 0.25), color="ink", width=0.9)


def work(c, x, y):
    small(c, x, y - 0.06)
    c.circle((x + 0.12, y + 0.16), 0.10, fill="white", color="accent", width=1.5)
    c.text((x + 0.12, y + 0.16), "?", color="accent")


@figure("e1-13-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Read a tree: 1 nearest relative, 2 one tree, many drawings,"
            " 3 cut a clade. Find a tree: 4 fewest changes, 5 votes in the DNA, 6 how sure. Use a tree: 7 trees at work. "
            "Arrows lead from the first group to the second and from the second to the third. Each box holds a small "
            "picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Read a tree", [("1  nearest relative", nearest), ("2  one tree, many drawings", turned), ("3  cut a clade", cut)]),
              ("Find a tree", [("4  fewest changes", changes), ("5  votes in the DNA", votes), ("6  how sure", sure)]),
              ("Use a tree", [("7  trees at work", work)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (head, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        c.text(((x0 + x1) / 2, H - 0.12), r"\strut\textbf{" + head + "}")
        for k, (name, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.29, name)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.04, mid), (b - 0.04, mid), color="ink", width=1.6)
