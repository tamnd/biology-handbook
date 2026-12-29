"""F5, Chapter 12, fig:f5-12-chapter-map. The path of the chapter in seven stops. Not to scale."""

from _f5_12 import CODE, bent, bird, poisson, rod, sheet, tree, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(0.95), 3.0)


def cell(c, x, y):
    rod(c, x, y, 0.2, 0.17, 12, 0.5, tint("accent", 0.35), "white", width=1.0)


def box(c, x, y):
    c.rounded_rect(x - 0.17, y - 0.15, x + 0.17, y + 0.15, 0.05, fill=tint("ink", 0.92), color="ink", width=1.0)
    c.segment((x - 0.5, y), (x - 0.19, y), color="ink", width=1.1, arrow="->")
    c.segment((x + 0.19, y), (x + 0.5, y), color="ink", width=1.1, arrow="->")


def hill(c, x, y, wide=0.86, high=0.5, mean=5, last=11):
    step = wide / (last + 1)
    top = poisson(mean, mean)
    for n in range(last + 1):
        a = x - wide / 2 + n * step
        c.polygon([(a, y - high / 2), (a + step, y - high / 2), (a + step, y - high / 2 + high * poisson(mean, n) / top),
                   (a, y - high / 2 + high * poisson(mean, n) / top)], fill=tint("accent", 0.45), color="ink", width=0.5)


def steps(c, x, y):
    ns = [2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 4]
    ts = [0, 0.09, 0.2, 0.26, 0.36, 0.4, 0.46, 0.6, 0.65, 0.78, 0.86, 0.95]
    pts = []
    for k, n in enumerate(ns):
        pts += [(x - 0.45 + 0.95 * ts[k], y - 0.33 + 0.12 * n), (x - 0.45 + 0.95 * ts[k + 1], y - 0.33 + 0.12 * n)]
    c.path(pts, color="accent", width=1.4)
    c.path([(x - 0.5, y + 0.3), (x - 0.5, y - 0.28), (x + 0.48, y - 0.28)], color="ink", width=0.8)


def robin(c, x, y):
    bird(c, x, y + 0.03, 0.9)


def beans(c, x, y):
    for dx, dy, fill in ((-0.42, 0.1, tint("ink", 0.35)), (-0.12, -0.13, "white")):
        c.polygon([(x + dx + 0.62 * a, y + dy + 0.62 * b) for a, b in
                   bent([(-0.3, 0.0), (-0.27, 0.14), (-0.13, 0.23), (0.0, 0.25), (0.13, 0.23), (0.27, 0.14),
                         (0.3, 0.0), (0.22, -0.1), (0.1, -0.08), (0.0, -0.04), (-0.1, -0.08), (-0.22, -0.1)])], fill=fill, color="ink", width=0.9)
    c.circle((x + 0.34, y), 0.19, fill=tint("ink", 0.88), color="ink", width=1.0)
    c.circle((x + 0.34, y), 0.145, color="ink", width=0.5)
    c.text((x + 0.34, y), "1", size="small", gap=0)


def early(c, x, y):
    tree(c, x, y + 0.27, 0.9, 0.18, 4, (1, 1), r=0.042, width=0.7)


TOP = [(cell, "two colours"), (box, "steps by chance"), (hill, "the spread at rest"), (steps, "Gillespie")]
LOW = [(robin, "dying out"), (beans, "beans and coins"), (early, "early luck")]


@figure("f5-12-chapter-map", size=SIZE, aspect="equal",
        alt="A path with seven stops. Top row: two colours, a cell with two halves; steps by chance, a box with two arrows; the spread at rest, a hill of bars; Gillespie, a stepped line. Bottom row: dying out, a small bird; beans and coins; early luck, a tree of cells with one early branch filled.")
def chapter_map(c):
    wid, hei = sheet(c, *SIZE)
    n = 0
    for y, stops in ((1.95, TOP), (0.45, LOW)):
        c.path([(0.03, y), (wid - 0.03, y)], color="muted", width=1.2, arrow="->")
        step = (wid - 0.1) / len(stops)
        for k, (icon, title) in enumerate(stops):
            n += 1
            x = 0.02 + step * (k + 0.5)
            icon(c, x, y + 0.55)
            c.point((x, y), color="ink", r=2.2)
            words(c, x, y - 0.18, str(n), color="muted")
            words(c, x, y - 0.36, title)
