"""P1, Chapter 13, fig:p1-13-chapter-map (index.md). Seven sections in three groups: light, gravity, touch."""

import numpy as np

from _p1_13 import GREY, SOFT, STEM, Tissue, bean, bent, blade, coil, dots, head, light, oval, pot, rod, say, sheath, w
from bhb.figlib import figure

W, H = w(1), 2.72
BW, BH = 1.17, 0.98
GAP = (W - 4 * BW - 0.04) / 3


def turns(c, x, y):
    light(c, x - 0.52, x - 0.30, y + 0.16)
    bean(c, bent(x + 0.10, y - 0.30, 0.16, 0.20, 46, 0.05), 0.34, wide=0.035)


def hat(c, x, y):
    light(c, x - 0.52, x - 0.30, y + 0.10)
    p = bent(x, y - 0.32, 0.6, 0.0, 0)
    sheath(c, p, 0.12)
    sheath(c, bent(x, y + 0.10, 0.21, 0.0, 0), 0.155, fill=GREY)


def cube(c, x, y):
    p = bent(x + 0.05, y - 0.32, 0.12, 0.34, 40)
    t = Tissue(p, 0.12, tip=0)
    c.polygon(t.edge(), fill=SOFT, color="ink", width=0.9)
    q = t.at(1.0, 0.45)
    a = np.radians(40)
    d, o = np.array([-np.sin(a), np.cos(a)]), np.array([np.cos(a), np.sin(a)])
    c.polygon([q - o * 0.05, q + o * 0.08, q + o * 0.08 + d * 0.13, q - o * 0.05 + d * 0.13], fill="white", color="ink", width=0.9)
    dots(c, [q + d * 0.045, q + d * 0.09 + o * 0.03], 0.018)


def cells(c, x, y):
    for u, long in ((-0.16, 0.34), (0.16, 0.60)):
        c.rounded_rect(x + u - 0.11, y - 0.30, x + u + 0.11, y - 0.30 + long, 0.03, fill=SOFT, color="ink", width=0.9)
        c.circle((x + u, y - 0.14), 0.035, fill=GREY, color=None)
    c.arrow((x + 0.40, y - 0.26), (x + 0.40, y + 0.28), color="ink", width=1.2)


def fallen(c, x, y):
    p = bent(x - 0.02, y - 0.10, 0.12, 0.26, 86, 0.10, start=0)
    rod(c, p, 0.05)
    for m in (62, -62):
        blade(c, p[-1], 90 + m, 0.20, 0.12, veins=0, width=0.6)
    r = bent(x - 0.04, y - 0.10, 0.12, 0.22, 76, 0.04, start=180)
    sheath(c, r, 0.05, fill="white")
    c.polygon(oval(x - 0.03, y - 0.10, 0.065, 0.045), fill=STEM, color="ink", width=0.8)


def twiner(c, x, y):
    c.rounded_rect(x - 0.035, y - 0.34, x + 0.035, y + 0.32, 0.01, fill="white", color="ink", width=0.8)
    coil(c, (x, y + 0.24), (x, y - 0.34), 0.085, 2.5, hand=1, width=1.5)
    for a, h in ((20, 0.14), (165, -0.05)):
        blade(c, (x + 0.08 * np.sign(90 - a), y + h), a, 0.26, 0.17, veins=0, width=0.7)


def folds(c, x, y):
    for m, up in ((-1, True), (1, False)):
        q = x + m * 0.24
        c.path([(q, y - 0.32), (q, y + 0.30)], color="ink", width=1.0)
        for k in range(8):
            h = y - 0.20 + 0.062 * k
            for s in (1, -1):
                c.polygon(oval(q + s * (0.085 if up else 0.028), h + (0 if up else 0.05), 0.075, 0.022, 0 if up else 90 - s * 16, n=16), fill=STEM, color="ink", width=0.4)


@figure("p1-13-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Light: 1 the bean turns, 2 the hidden tip, 3 auxin, 4 a longer cell. Gravity: 5 down and up. Touch: "
            "6 twiners, 7 a leaf folds. Arrows lead down each column and on to the next one, and each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    cols = [[("1  the bean turns", turns), ("2  the hidden tip", hat)], [("3  auxin", cube), ("4  a longer cell", cells)], [("5  down and up", fallen)],
            [("6  twiners", twiner), ("7  a leaf folds", folds)]]
    mid = (H - 0.30) / 2
    x = [0.02 + k * (BW + GAP) for k in range(4)]
    head(c, (x[0] + x[1] + BW) / 2, H - 0.12, "Light")
    head(c, x[2] + BW / 2, H - 0.12, "Gravity")
    head(c, x[3] + BW / 2, H - 0.12, "Touch")
    for x0, boxes in zip(x, cols, strict=True):
        n = len(boxes)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.60 - 1.20 * k
            c.rounded_rect(x0, y - BH / 2, x0 + BW, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, x0 + BW / 2, y + 0.10)
            say(c, x0 + BW / 2, y - 0.37, words)
        if n == 2:
            c.arrow((x0 + BW / 2, mid + 0.10), (x0 + BW / 2, mid - 0.10), color="ink", width=1.4)
    for k in range(3):
        c.arrow((x[k] + BW + 0.01, mid), (x[k + 1] - 0.01, mid), color="ink", width=1.4)
    _ = pot
