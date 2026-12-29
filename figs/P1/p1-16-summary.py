"""P1, Chapter 16, fig:p1-16-summary (summary.md). The chapter in three panels: alike, onto land, the many."""

import numpy as np

from _p1_16 import GREY, PETAL, ball, head, leaf, say, w
from bhb.figlib import figure

W, H = w(1), 2.72
EDGES = [(0.02, 1.70), (1.78, 3.56), (3.64, W - 0.02)]


def sprig(c, x, y):
    c.path([(x, y - 0.19), (x, y + 0.12)], color="ink", width=1.2)
    for m, v in ((1, -0.08), (-1, -0.02), (1, 0.05), (-1, 0.09)):
        leaf(c, (x, y + v), 90 - m * 52, 0.19, 0.075, width=0.5, rib=False)
    leaf(c, (x, y + 0.10), 90, 0.12, 0.05, width=0.5, rib=False)


def alike(c, x0, x1):
    ys = [2.10, 1.66, 1.18, 0.74]
    a, b, d, e = x0 + 0.10, x0 + 0.34, x0 + 0.68, x0 + 1.12
    p, q = (ys[0] + ys[1]) / 2, (ys[2] + ys[3]) / 2
    for s in (((a, (p + q) / 2), (b, (p + q) / 2)), ((b, q), (b, p)), ((b, p), (d, p)), ((b, q), (d, q)), ((d, ys[1]), (d, ys[0])), ((d, ys[3]), (d, ys[2])), *(((d, y), (e, y)) for y in ys)):
        c.path(list(s), color="ink", width=1.4)
    sprig(c, x0 + 1.38, ys[0])
    ball(c, x0 + 1.38, ys[1], 0.20, "cactus", width=0.6)
    ball(c, x0 + 1.38, ys[2], 0.20, "spurge", width=0.6)
    sprig(c, x0 + 1.38, ys[3])
    say(c, (x0 + x1) / 2, 0.36, "one form,")
    say(c, (x0 + x1) / 2, 0.18, "two origins")


def land(c, x0, x1):
    words = ["wax and spores", "water pipes", "seed", "flower"]
    d, x, y = 0.21, x0 + 0.14, 0.76
    pts = []
    for k, t in enumerate(words):
        pts += [(x + d * k, y + 0.40 * k), (x + d * (k + 1), y + 0.40 * k)]
        say(c, x + d * (k + 1) + 0.05, y + 0.40 * k, t, pos="right")
    c.path(pts, color="accent", width=2.4)
    say(c, (x0 + x1) / 2, 0.36, "four new things,")
    say(c, (x0 + x1) / 2, 0.18, "one after another")


def person(c, x, y):
    """A person who holds a camera."""
    c.circle((x, y + 0.40), 0.085, fill=GREY, color="ink", width=0.7)
    c.polygon([(x - 0.11, y), (x - 0.12, y + 0.20), (x - 0.07, y + 0.29), (x + 0.07, y + 0.29), (x + 0.12, y + 0.20), (x + 0.11, y)], fill=GREY, color="ink", width=0.7)
    c.path([(x + 0.07, y + 0.22), (x + 0.20, y + 0.14), (x + 0.26, y + 0.28)], color="ink", width=2.4)
    c.rounded_rect(x + 0.19, y + 0.27, x + 0.36, y + 0.39, 0.02, fill="white", color="ink", width=0.9)
    c.circle((x + 0.275, y + 0.33), 0.035, fill="ink", color=None)


def crowd(c, x0, x1):
    a, b, y = x0 + 0.12, x1 - 0.12, 1.98
    cut = a + (b - a) * 0.91
    c.polygon([(a, y - 0.13), (cut, y - 0.13), (cut, y + 0.13), (a, y + 0.13)], fill=PETAL, color="ink", width=0.9)
    c.polygon([(cut, y - 0.13), (b, y - 0.13), (b, y + 0.13), (cut, y + 0.13)], fill="white", color="ink", width=0.9)
    for u in np.arange(-0.10, 0.13, 0.05):
        c.path([(cut, y + u - 0.02), (b, y + u + 0.02)], color="ink", width=0.5)
    say(c, (a + cut) / 2, y, "91")
    say(c, b - 0.03, y - 0.25, "9")
    say(c, a, y - 0.25, "with flowers", pos="right")
    n = 9
    for k in range(n):
        x = a + 0.05 + (b - a - 0.10) * k / (n - 1)
        c.circle((x, 1.33), 0.045, fill="white" if k % 4 == 3 else "ink", color="ink", width=0.8)
    c.path([(a, 1.22), (b, 1.22)], color="ink", width=0.7)
    person(c, (x0 + x1) / 2 - 0.08, 0.60)
    say(c, (x0 + x1) / 2, 0.36, "records tell of")
    say(c, (x0 + x1) / 2, 0.18, "plants and people")


@figure("p1-16-summary", size=(W, H), aspect="equal",
        alt="Three panels. Alike: a small tree with four tips, in which two balls stand far apart, each beside a leafy plant. Onto land: a line that rises in four steps with "
            "the words wax and spores, water pipes, seed, flower. The many: a bar of 100 parts, 91 for flowering plants and 9 for all others, above a row of records with a "
            "person holding a camera.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, part in zip(EDGES, ("Alike", "Onto land", "The many"), (alike, land, crowd), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        part(c, x0, x1)
