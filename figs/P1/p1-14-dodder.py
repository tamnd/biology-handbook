"""P1, Chapter 14, fig:p1-14-dodder (section 6). Dodder on a stem, and a cut through one contact (after micrographs of Cuscuta campestris, jhu2022)."""

import numpy as np

from _p1_14 import DODDER, LEAF, OVATE, STEM, XYLEM, blade, cells, coil, lead, line, ray, say, sh, w
from bhb.figlib import figure, tint

PANELS = 2
W, H = w(1), 3.10
PALE = tint("rna", 0.70)


def whole(c):
    x = 1.30
    line(c, (1.10, 0.42), (0.80, 0.30), (0.55, 0.42), (0.36, 0.34), color="ink", width=6.2)
    coil(c, x, 0.42, 1.92, 3, 0.235, 0.085, STEM, True)
    c.polygon([(x - 0.15, 0.10), (x + 0.15, 0.10), (x + 0.13, 2.42), (x - 0.13, 2.42)], fill=STEM, color="plastid", width=0.9)
    for y, d, m in ((2.05, 28, 1), (0.98, 152, -1)):
        p = ray((x + m * 0.12, y), d, 0.16)
        line(c, (x + m * 0.12, y), p, color=STEM, width=2.6)
        blade(c, OVATE, p, d - m * 12, 0.86)
    coil(c, x, 0.42, 1.92, 3, 0.235, 0.085, STEM, False)
    line(c, (1.12, 0.40), (0.80, 0.30), (0.55, 0.42), (0.36, 0.34), color=DODDER, width=5.0)
    line(c, (1.075, 1.94), (1.00, 2.12), (0.78, 2.24), (0.62, 2.40), color="ink", width=6.2)
    line(c, (1.075, 1.93), (1.00, 2.12), (0.78, 2.24), (0.62, 2.40), color=DODDER, width=5.0)
    say(c, 1.74, 0.30, "host stem", pos="right")
    lead(c, (1.72, 0.30), (1.38, 0.24))
    say(c, 2.20, 1.36, "disc")
    lead(c, (2.01, 1.36), (1.39, 1.075))


def cut(c):
    # the host, cut along: skin, inner cells, and two water vessels
    x0, x1, x = 0.03, 1.72, 0.92
    cells(c, [x0, 0.25, 0.50, 0.75, 1.10, 1.36, 1.58, x1], 1.28, 1.42, fill=LEAF, gap=0.02, r=0.02)
    cells(c, [x0, 0.24, 0.52, 0.80, 1.06, 1.33, x1], 1.02, 1.28, fill=tint("plastid", 0.78), gap=0.02)
    cells(c, [x0, 0.38, 0.66, 1.20, 1.46, x1], 0.76, 1.02, fill=tint("plastid", 0.78), gap=0.02)
    cells(c, [x0, 0.26, 0.55, 1.28, 1.58, x1], 0.50, 0.76, fill=tint("plastid", 0.78), gap=0.02)
    for y in (0.40, 0.21):
        c.polygon([(x0, y - 0.075), (x1, y - 0.075), (x1, y + 0.075), (x0, y + 0.075)], fill=XYLEM, color="ink", width=2.2)
        for u in np.arange(x0 + 0.10, x1 - 0.03, 0.13):
            c.path([(u, y - 0.07), (u, y + 0.07)], color="ink", width=0.8)
    # the dodder: round stem, wedge, fingers, vessels
    t = np.radians(np.linspace(-62, 242, 60))
    ring = np.stack([x + 0.50 * np.cos(t), 1.90 + 0.46 * np.sin(t)], 1)
    left = [(x - 0.30, 1.44), (x - 0.17, 1.38), (x - 0.115, 1.26), (x - 0.13, 1.08), (x - 0.20, 0.92)]
    right = [(2 * x - a, b) for a, b in left]
    body = np.vstack([ring, sh.spline(left, 5), sh.spline(right[::-1], 5)])
    fingers = [([(x - 0.12, 0.98), (x - 0.24, 0.84), (x - 0.37, 0.72)], 0.085), ([(x - 0.08, 0.96), (x - 0.15, 0.76), (x - 0.22, 0.57)], 0.085), ([(x + 0.12, 0.98), (x + 0.24, 0.84), (x + 0.37, 0.72)], 0.085),
               ([(x + 0.08, 0.96), (x + 0.15, 0.76), (x + 0.22, 0.57)], 0.085)]
    for p, k in fingers:
        q = sh.spline(p, 8)
        c.polygon(sh.union([sh.tube(q, k), np.stack([q[-1][0] + 0.5 * k * np.cos(np.linspace(0, 6.2, 20)), q[-1][1] + 0.5 * k * np.sin(np.linspace(0, 6.2, 20))], 1)], 0.006, 1.5, step=0.012), fill=PALE, color="ink", width=0.9)
    c.polygon(body, fill=PALE, color="ink", width=1.3)
    for k in range(3):
        for m in (1, -1):
            c.spline([(x + m * (0.17 - 0.05 * k), 1.46), (x + m * (0.085 - 0.018 * k), 1.24), (x + m * (0.12 - 0.02 * k), 0.98)], color="ink", width=0.5)
    c.polygon(sh.tube(np.array([(x, 2.02), (x, 1.60), (x, 1.20), (x, 0.80), (x, 0.46)]), np.array([0.13, 0.11, 0.062, 0.062, 0.075])), fill=XYLEM, color="ink", width=1.5)
    for y in np.arange(0.56, 2.0, 0.11):
        k = 0.028 if y < 1.35 else 0.045
        c.path([(x - k, y), (x + k, y)], color="ink", width=0.7)
    for y, v, words, at in ((2.18, 2.10, "dodder", x + 0.38), (1.52, 1.35, "skin of the host", 1.68), (1.00, 0.72, "finger", x + 0.40), (0.30, 0.38, "water vessel", 1.70)):
        say(c, 1.88, y, words, pos="right")
        lead(c, (1.87, y), (at, v))


@figure("p1-14-dodder", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Panel a: a green stem with two leaves, and a yellow-orange leafless string that winds round it three times. Where the string touches the stem it has small round discs. Panel b: a "
            "cut through one contact. Above is the round stem of the dodder with a strand of water vessels. A wedge of cells goes from it through the skin of the host. Its tip spreads "
            "into finger-like cells, and a thin strand of vessels in its middle joins the water vessels of the host.")
def dodder(a, b):
    for c in (a, b):
        c.view(0, 2.6, 0, 2.52)
    whole(a)
    a.caption = "dodder on a stem"
    cut(b)
    b.caption = "a cut through one contact"
