"""A1, Chapter 3, fig:a1-03-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _a1_03 import GREY, animal, bold, crab, line, say, w
from bhb.figlib import figure

W, H = w(0.95), 3.12
BH = 0.86
COLS = [(0.02, 1.50), (1.84, 3.20), (3.54, W - 0.02)]


def small(c, x, y, xs=(-0.30, -0.10, 0.10, 0.30), top=0.22, slope=1.1, flip=1, width=1.2):
    """A small tree whose tips leave one by one."""
    last = xs[-1]
    nodes = [((a + last) / 2, top - slope * (last - a) / 2) for a in xs[:-1]]
    for a, n in zip(xs[:-1], nodes, strict=True):
        line(c, (x + flip * a, y + top), (x + flip * n[0], y + n[1]), width=width)
    line(c, (x + flip * last, y + top), (x + flip * nodes[0][0], y + nodes[0][1]), width=width)


def row(c, x, y):
    animal(c, "tuna", x - 0.44, y - 0.06, 0.38)
    animal(c, "human", x + 0.44, y - 0.18, 0.44)
    c.arrow((x - 0.15, y + 0.03), (x + 0.24, y + 0.03), color="accent", width=1.7)


def turned(c, x, y):
    small(c, x - 0.38, y, xs=(-0.24, 0.0, 0.24))
    small(c, x + 0.38, y, xs=(-0.24, 0.0, 0.24), flip=-1)
    c.arrow((x - 0.11, y - 0.10), (x + 0.11, y - 0.10), color="accent", width=1.4)


def bars(c, x, y):
    line(c, (x - 0.48, y), (x + 0.48, y), width=1.4)
    for dx, fill, edge in ((-0.20, "white", "ink"), (0.20, "accent", "accent")):
        c.polygon([(x + dx - 0.04, y - 0.13), (x + dx + 0.04, y - 0.13), (x + dx + 0.04, y + 0.13), (x + dx - 0.04, y + 0.13)], fill=fill, color=edge, width=1.3)


def shape(c, x, y):
    crab(c, x, y + 0.01, 0.52)


def eyes(c, x, y):
    animal(c, "fish", x - 0.30, y - 0.10, 0.46)
    animal(c, "blind", x + 0.30, y - 0.10, 0.46, color="accent")


def outline(c, x, y):
    kw = dict(color="ink", width=1.2)
    c.path([(x + 0.34, y + 0.21), (x - 0.24, y + 0.21), (x - 0.24, y - 0.05), (x - 0.06, y - 0.05)], **kw)
    c.path([(x + 0.34, y + 0.08), (x - 0.06, y + 0.08), (x - 0.06, y - 0.16), (x + 0.12, y - 0.16)], **kw)
    c.path([(x + 0.34, y - 0.07), (x + 0.12, y - 0.07), (x + 0.12, y - 0.24), (x + 0.34, y - 0.24)], **kw)
    c.segment((x - 0.34, y + 0.08), (x - 0.24, y + 0.08), **kw)
    c.text((x - 0.44, y + 0.08), "?", color="accent")


def many(c, x, y):
    for n, dx in ((1, -0.44), (3, -0.24), (15, 0.22)):
        cols = 1 if n < 15 else 5
        for k in range(n):
            c.circle((x + dx + 0.13 * (k % cols - (cols - 1) / 2), y - 0.02 + 0.15 * (k // cols - (n // cols - 1) / 2)), 0.042,
                     fill="accent" if n == 15 else GREY, color=None)


@figure("a1-03-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. From ladder to tree: 1 the row, 2 read the tree. Three hard "
            "cases: 3 old traits, 4 old shapes, 5 lost eyes. The whole tree: 6 all living animals, 7 count the trees. Arrows "
            "lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("From ladder to tree", [("1  the row", row), ("2  read the tree", turned)]),
              ("Three hard cases", [("3  old traits", bars), ("4  old shapes", shape), ("5  lost eyes", eyes)]),
              ("The whole tree", [("6  all living animals", outline), ("7  count the trees", many)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (head, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        bold(c, (x0 + x1) / 2, H - 0.12, head)
        for k, (name, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.29, name)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.04, mid), (b - 0.04, mid), color="ink", width=1.6)
