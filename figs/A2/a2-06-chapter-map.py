"""A2, Chapter 6, fig:a2-06-chapter-map (index.md). Seven sections in three groups, with a small picture for each. The body and the brain are the shared outlines of the volume."""

from _a2_06 import GREY, MAIN, NERVE, SKIN, closed, fist, flame, hammer, head, line, oval, pan, say, tube, w
from _a2_body import TONE, Body
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.90, 3.58), (3.82, W - 0.02)]


def finger(c, x, y):
    c.polygon(tube([(x - 0.62, y + 0.02), (x - 0.20, y + 0.05), (x + 0.10, y - 0.02), (x + 0.30, y - 0.07)], (0.22, 0.21, 0.19, 0.15)), fill=SKIN, color="ink", width=1.0)
    line(c, (x + 0.24, y - 0.05), (x - 0.10, y + 0.05), (x - 0.62, y + 0.02), color="accent", width=1.6)
    for a, b in (((0.38, 0.06), (0.52, 0.14)), ((0.41, -0.04), (0.58, -0.04)), ((0.38, -0.14), (0.52, -0.22))):
        c.segment((x + a[0], y + a[1]), (x + b[0], y + b[1]), color="ink", width=1.1)


def ruler(c, x, y):
    c.polygon([(x - 0.04, y - 0.24), (x + 0.12, y - 0.24), (x + 0.12, y + 0.26), (x - 0.04, y + 0.26)], fill="white", color="ink", width=1.0)
    for k in range(8):
        c.segment((x - 0.04, y - 0.18 + 0.06 * k), (x + (0.05 if k % 2 else 0.01), y - 0.18 + 0.06 * k), color="ink", width=0.7)
    for m, a in ((-1, -0.52), (1, 0.60)):
        c.polygon(tube([(x + a, y - 0.12), (x + a / 1.9, y - 0.04), (x + (0.20 if m > 0 else -0.12), y - 0.12)], (0.17, 0.14, 0.10)), fill=SKIN, color="ink", width=0.9)


def body(c, x, y):
    b = Body(c, view="front", at=(x, y - 0.27), s=0.55 / 1719)
    b.draw("surface/skin", fill=TONE["skin"], width=0.8, layer=MAIN)
    b.draw("nerves/brain", fill="accent", width=0.3, layer=MAIN)
    c.segment(b.p(0, 1118), b.p(0, 1560), color="accent", width=1.8)


def knee(c, x, y):
    c.polygon(tube([(x - 0.62, y + 0.16), (x - 0.30, y + 0.17), (x + 0.02, y + 0.15), (x + 0.09, y - 0.02), (x + 0.06, y - 0.25)], (0.22, 0.21, 0.18, 0.15, 0.11)), fill=SKIN, color="ink", width=1.0)
    hammer(c, x + 0.17, y + 0.03, 0.62, 12)


def hot_pan(c, x, y):
    pan(c, x - 0.36, y + 0.04, 0.72)
    fist(c, x - 0.52, y + 0.045, 0.50)
    flame(c, x + 0.16, y - 0.26, 0.44)
    flame(c, x + 0.34, y - 0.26, 0.44)


def pairs(c, x, y):
    heart = closed((x, y - 0.22), (x - 0.17, y - 0.02), (x - 0.18, y + 0.12), (x - 0.09, y + 0.19), (x, y + 0.13), (x + 0.09, y + 0.19), (x + 0.18, y + 0.12), (x + 0.17, y - 0.02))
    line(c, (x - 0.62, y + 0.14), (x - 0.40, y + 0.12), (x - 0.18, y + 0.04), color="accent", width=1.6)
    line(c, (x + 0.62, y + 0.14), (x + 0.40, y + 0.12), (x + 0.18, y + 0.04), color="accent", width=1.6, dash="dashed")
    c.polygon(heart, fill=TONE["blood"], color="ink", width=1.0)
    c.circle((x - 0.42, y + 0.12), 0.035, fill="accent", color="accent")
    c.circle((x + 0.28, y + 0.08), 0.035, fill="white", color="accent", width=1.2)


def brain(c, x, y):
    b = Body(c, view="side", at=(x, y), s=0.52 / 180, about=(-2, 1626))
    b.draw("nerves/cerebellum", "nerves/brainstem", fill=GREY, width=0.8, layer=MAIN)
    b.draw("nerves/brain", fill=NERVE, width=1.0, layer=MAIN)
    c.polygon(oval(*b.p(-48, 1622), 0.075, 0.05), fill="accent", color="ink", width=0.7)


@figure("a2-06-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The wires: 1 speed of a touch, 2 a falling ruler, 3 the map. Answers without an order: 4 a knee, 5 a hot pan, 6 two "
            "sets of nerves. The brain: 7 what damage taught. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The wires", [("1  speed of a touch", finger), ("2  a falling ruler", ruler), ("3  the map", body)]),
              ("Answers without an order", [("4  a knee", knee), ("5  a hot pan", hot_pan), ("6  two sets of nerves", pairs)]),
              ("The brain", [("7  what damage taught", brain)])]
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
