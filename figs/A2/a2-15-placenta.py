"""A2, Chapter 15, fig:a2-15-placenta (section 5). The placenta in the wall of the uterus, and the end of one villus with the two bloods. Not to scale."""

import numpy as np

from _a2_15 import BLUE, RED, ROSE, VIOLET, closed, lead, line, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.35
BLOOD = "#F1D2D9"
TWIG = "#F6E3C8"


def tree(c, x, y, s):
    """A villus with side twigs that grows up from (x, y)."""
    limbs = [[(0, 0), (0.0, 0.40), (0.02, 0.92)], [(0, 0.30), (-0.13, 0.48), (-0.15, 0.70)], [(0, 0.42), (0.14, 0.58), (0.17, 0.80)],
             [(0, 0.16), (0.14, 0.26), (0.18, 0.40)], [(0.0, 0.10), (-0.13, 0.20), (-0.17, 0.33)], [(0.01, 0.62), (-0.10, 0.76), (-0.10, 0.93)]]
    for color, width in (("ink", 6.0), (TWIG, 4.4)):
        for q in limbs:
            c.spline([(x + s * u, y + s * v) for u, v in q], color=color, width=width, cap="round")
    for q in limbs:
        c.spline([(x + s * u, y + s * v) for u, v in q], color=VIOLET, width=1.1, cap="round")


@figure("a2-15-placenta", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two panels. Panel a: the placenta as a flat disc in the wall of the uterus, with the cord leading down from its middle. Tree-like villi stand in a room that is filled with the mother's blood. "
            "Panel b: one villus drawn large. Inside the twig runs a loop of a vessel with the child's blood. Around it is the mother's blood. Between the two lies a thin wall. "
            "Arrows show oxygen and glucose going into the villus, and carbon dioxide and urea going out.")
def placenta(a, b):
    for c in (a, b):
        c.view(0, 2.62, 0, 2.86)
    a.caption = "the placenta"
    b.caption = "the end of one villus"
    a.polygon(closed([(0.05, 2.02), (0.40, 2.44), (1.31, 2.58), (2.22, 2.44), (2.57, 2.02), (2.57, 1.62), (2.40, 1.36), (2.28, 1.24), (0.34, 1.24), (0.22, 1.36), (0.05, 1.62)], 6), fill=ROSE, color="ink", width=1.0)
    a.polygon(closed([(0.30, 1.60), (0.52, 2.06), (1.31, 2.20), (2.10, 2.06), (2.32, 1.60), (2.20, 1.20), (0.42, 1.20)], 8), fill=BLOOD, color="ink", width=0.9)
    for x, color, d in ((0.62, RED, -1), (1.02, BLUE, 1), (1.62, RED, -1), (2.02, BLUE, 1)):
        top = 2.52 if 0.8 < x < 1.8 else 2.44
        a.segment((x, 1.98), (x, top), color=color, width=7.0)
        a.arrow(*(((x, 2.40), (x, 2.04)) if d < 0 else ((x, 2.04), (x, 2.40))), color="white", width=1.2)
    a.polygon(closed([(0.34, 1.32), (0.80, 1.20), (1.31, 1.16), (1.82, 1.20), (2.28, 1.32), (2.24, 1.18), (1.82, 1.06), (1.31, 1.02), (0.80, 1.06), (0.38, 1.18)], 6), fill=TWIG, color="ink", width=0.9)
    for x in (0.66, 1.10, 1.54, 1.98):
        tree(a, x, 1.20, 0.78)
    cord = np.array([(1.31, 1.08), (1.33, 0.80), (1.22, 0.52), (1.30, 0.22), (1.26, 0.03)])
    a.spline(cord, color="ink", width=15.5)
    a.spline(cord, color=TWIG, width=13.6)
    a.spline(cord + (-0.055, 0), color=BLUE, width=2.4)
    a.spline(cord + (0.055, 0), color=BLUE, width=2.4)
    a.spline(cord, color=RED, width=3.6)
    say(a, 1.31, 2.74, "wall of the uterus")
    lead(a, (0.70, 2.74), (0.40, 2.74), (0.30, 2.24))
    say(a, 0.42, 0.84, "mother's")
    say(a, 0.42, 0.68, "blood")
    lead(a, (0.44, 0.94), (0.47, 1.54))
    say(a, 2.14, 0.84, "villi")
    lead(a, (2.10, 0.94), (2.0, 1.42))
    say(a, 1.96, 0.32, "cord")
    lead(a, (1.66, 0.32), (1.40, 0.32))

    b.rounded_rect(0.04, 0.10, 2.58, 2.78, 0.08, fill=BLOOD, color=None)
    out = [(0.86, 0.10), (0.84, 0.90), (0.80, 1.55), (0.94, 2.02), (1.31, 2.20), (1.68, 2.02), (1.82, 1.55), (1.78, 0.90), (1.76, 0.10)]
    p = curve_(out)
    b.polygon(p, fill=TWIG, color="ink", width=1.6)
    left, right = [(1.10, 0.10), (1.08, 0.90), (1.05, 1.50)], [(1.57, 1.50), (1.54, 0.90), (1.52, 0.10)]
    loop = curve_(left + [(1.12, 1.86), (1.31, 1.96), (1.50, 1.86)] + right)
    b.path(loop, color="ink", width=11.0)
    n = len(loop)
    b.path(loop[:n // 2 + 1], color=BLUE, width=9.4)
    b.path(loop[n // 2:], color=RED, width=9.4)
    k = lambda f: loop[int(f * (n - 1))]
    for f, g in ((0.12, 0.22), (0.80, 0.90)):
        b.arrow(k(f), k(g), color="white", width=1.6)
    say(b, 1.31, 2.62, "mother's blood")
    for y, words in ((1.68, "oxygen"), (1.04, "glucose")):
        say(b, 0.40, y + 0.14, words)
        b.arrow((0.16, y), (0.98, y), color="ink", width=1.5)
    for y, rows in ((1.68, ("carbon", "dioxide")), (1.04, ("urea",))):
        b.arrow((1.66, y), (2.44, y), color="ink", width=1.5)
        for j, words in enumerate(reversed(rows)):
            say(b, 2.21, y + 0.14 + 0.16 * j, words)
    say(b, 0.44, 0.30, "child's blood")
    lead(b, (0.60, 0.40), (1.05, 0.62))


def curve_(pts):
    return sh.spline(pts, 14)
