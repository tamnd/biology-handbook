"""B1, Chapter 13, fig:b1-13-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _b1_13 import GREY, PALE, SOFT, aphid, head, oval, put, rod, say, squid, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.55), (1.88, 3.41), (3.74, 5.27)]


def count(c, x, y):
    for i in range(6):
        for j in range(3):
            c.circle((x - 0.62 + 0.10 * i, y - 0.10 + 0.13 * j), 0.036, fill="white", color="ink", width=0.7)
            rod(c, x + 0.13 + 0.10 * i, y - 0.10 + 0.13 * j, 0.085, 0.042, 40)


def body(c, x, y):
    q = put(x, y + 0.02, 0.50)
    c.polygon(q(oval(0, 0.36, 0.15, 0.17)), fill=PALE, color="ink", width=0.8)
    c.polygon(q(sh.spline([(-0.40, -0.50), (-0.42, 0.02), (-0.30, 0.13), (0.0, 0.16), (0.30, 0.13), (0.42, 0.02), (0.40, -0.50)], 6)), fill=PALE, color="ink", width=0.8)
    c.spline(q([(-0.17, -0.40), (-0.18, -0.10), (0.0, -0.08), (0.18, -0.10), (0.17, -0.40), (0.0, -0.44)]), color="accent", width=2.6)


def baby(c, x, y):
    q = put(x, y, 0.95)
    c.polygon(q(sh.spline([(-0.46, 0.0), (-0.30, 0.15), (0.05, 0.19), (0.30, 0.10), (0.30, -0.12), (0.05, -0.19), (-0.30, -0.13)], 8, closed=True)), fill="white", color="ink", width=0.9)
    c.polygon(q(oval(0.31, 0.0, 0.135, 0.145)), fill=PALE, color="ink", width=0.9)
    c.spline(q([(0.33, 0.055), (0.355, 0.045), (0.37, 0.055)]), color="ink", width=0.8)
    c.spline(q([(0.33, -0.055), (0.355, -0.065), (0.37, -0.055)]), color="ink", width=0.8)
    for u in (-0.26, -0.08, 0.10):
        c.spline(q([(u, 0.17), (u + 0.09, 0.02), (u + 0.03, -0.165)]), color=GREY, width=0.7)


def study(c, x, y):
    for m, n in ((-1, 5), (1, 5)):
        for k in range(n):
            u, v = [(0, 0.12), (-0.13, 0.03), (0.13, 0.03), (-0.07, -0.12), (0.08, -0.12)][k]
            fill = "accent" if (m, k) in ((-1, 0), (-1, 3), (-1, 4), (1, 1)) else "white"
            c.circle((x + m * 0.42 + u, y + v), 0.052, fill=fill, color="ink", width=0.7)
    c.text((x, y), r"\textbf{?}")


@figure("b1-13-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The count: 1 how many, 2 where. The partners: 3 first microbes, 4 a squid's lamp, 5 aphids. The study: "
            "6 gut studies. Arrows lead from the first group to the second and from the second to the third.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The count", [("1  how many", count), ("2  where", body)]),
              ("The partners", [("3  first microbes", baby), ("4  a squid's lamp", lambda c, x, y: squid(c, x, y + 0.05, 0.84, detail=False)), ("5  aphids", lambda c, x, y: aphid(c, x, y, 0.92, fill=SOFT, detail=False))]),
              ("The study", [("6  gut studies", study)])]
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
