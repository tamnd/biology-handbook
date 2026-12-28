"""A1, Chapter 10, fig:a1-10-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _a1_10 import GREY, SHADE, beetle, centipede, head, limb, line, oval, say, spider, w, woodlouse
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.88, 3.50), (3.76, W - 0.02)]


def plates(c, x, y):
    woodlouse(c, x, y, 0.92, front=SHADE, back=SHADE, edge="ink", width=0.5)


def skeleton(c, x, y):
    c.polygon(oval(x, y, 0.42, 0.24), fill="accent", color="ink", width=0.7)
    c.polygon(oval(x, y, 0.36, 0.185), fill="white", color="ink", width=0.7)
    c.polygon(oval(x, y, 0.13, 0.08), fill=GREY, color="ink", width=0.7)
    for m in (1, -1):
        c.segment((x + m * 0.24, y - 0.13), (x + m * 0.24, y + 0.13), color=GREY, width=3.0)


def moult(c, x, y):
    woodlouse(c, x + 0.02, y, 0.92, front="white", back=None, edge="ink", width=0.5, limb="muted")
    woodlouse(c, x - 0.10, y, 0.92, front=None, back="accent", edge="ink", width=0.5)


def limbs(c, x, y):
    for k, (kind, s) in enumerate((("feeler", 0.42), ("jaw", 0.60), ("claw", 0.42), ("leg", 0.45), ("paddle", 0.70))):
        limb(c, x - 0.48 + 0.24 * k, y + 0.24, s, kind, fill="accent" if k == 2 else GREY)


def groups(c, x, y):
    spider(c, x - 0.42, y + 0.02, 0.44)
    centipede(c, x + 0.24, y + 0.13, 0.62)
    beetle(c, x + 0.26, y - 0.13, 0.38)


def forked(c, x, y):
    for p in ([(-0.50, 0.0), (-0.24, 0.17), (0.16, 0.17)], [(-0.50, 0.0), (-0.24, -0.17), (0.16, -0.17)], [(-0.09, -0.17), (-0.02, 0.0), (0.16, 0.0)]):
        c.path([(x + u, y + v) for u, v in p], color="ink", width=1.1)
    c.circle((x - 0.06, y - 0.085), 0.05, fill="accent", color=None)
    centipede(c, x + 0.38, y + 0.17, 0.32)
    beetle(c, x + 0.36, y, 0.24)
    woodlouse(c, x + 0.36, y - 0.18, 0.30)


def many(c, x, y):
    for k, (h, f) in enumerate(((0.44, "accent"), (0.10, GREY), (0.08, GREY), (0.05, GREY))):
        c.polygon([(x - 0.42 + 0.22 * k, y - 0.20), (x - 0.26 + 0.22 * k, y - 0.20), (x - 0.26 + 0.22 * k, y - 0.20 + h), (x - 0.42 + 0.22 * k, y - 0.20 + h)], fill=f, color="ink", width=0.6)
    line(c, (x - 0.50, y - 0.20), (x + 0.50, y - 0.20), width=0.8)


@figure("a1-10-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Skin: 1 plates and joints, 2 a skeleton outside, 3 the moult. Limbs: 4 one row of limbs, 5 four groups. History: 6 the tree, "
            "7 why so many. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    grp = [("Skin", [("1  plates, joints", plates), ("2  outer skeleton", skeleton), ("3  the moult", moult)]),
           ("Limbs", [("4  a row of limbs", limbs), ("5  four groups", groups)]),
           ("History", [("6  the tree", forked), ("7  why so many?", many)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, grp, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
