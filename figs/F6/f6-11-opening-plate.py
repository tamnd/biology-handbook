"""F6, Chapter 11, fig:f6-11-opening-plate (index.md). Weldon's twelve dice of 1894 and a machine without a hand."""

import numpy as np

from _f6_11 import GLASS, code, die, head, put, rect, say, screen, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.10
FALL = [(1.30, 2.02, 5, 20), (1.62, 1.78, 6, -25), (1.36, 1.62, 2, 50), (1.80, 1.42, 1, 10)]
LAND = [(0.42, 3), (0.72, 6), (1.02, 5), (1.32, 2), (1.62, 4), (1.92, 6), (0.87, 1), (1.17, 4)]


def crab(c, x, y, s):
    """A shore crab from above: a broad shell with teeth at its front edge, two claws, eight walking legs."""
    q = put(x, y, s)
    body = tint("wall", 0.40)
    for m in (-1, 1):
        for knee, foot in (((0.72, 0.16), (0.98, -0.02)), ((0.74, 0.02), (0.98, -0.22)), ((0.70, -0.12), (0.88, -0.40)), ((0.58, -0.24), (0.68, -0.52))):
            leg = sh.spline([(0.36 * m, -0.02 + 0.4 * knee[1]), (knee[0] * m, knee[1]), (foot[0] * m, foot[1])], 8)
            c.path(q(leg), color="ink", width=3.4)
            c.path(q(leg), color=body, width=2.2)
        arm = sh.spline([(0.36 * m, 0.16), (0.62 * m, 0.34), (0.50 * m, 0.56)], 8)
        c.path(q(arm), color="ink", width=5.0)
        c.path(q(arm), color=body, width=3.6)
        claw = np.array([(0.52, 0.50), (0.62, 0.62), (0.52, 0.80), (0.34, 0.90), (0.44, 0.74), (0.26, 0.80), (0.34, 0.62)]) * (m, 1)
        c.polygon(q(sh.spline(claw, 6, closed=True)), fill=body, color="ink", width=0.8)
    shell = [(-0.14, 0.36), (0.14, 0.36), (0.24, 0.33), (0.30, 0.35), (0.35, 0.28), (0.41, 0.28), (0.44, 0.20), (0.50, 0.17), (0.46, 0.05), (0.34, -0.18), (0.20, -0.30), (-0.20, -0.30), (-0.34, -0.18), (-0.46, 0.05), (-0.50, 0.17), (-0.44, 0.20), (-0.41, 0.28), (-0.35, 0.28), (-0.30, 0.35), (-0.24, 0.33)]
    c.polygon(q(shell), fill=body, color="ink", width=1.0)
    c.path(q(sh.spline([(-0.22, 0.12), (-0.10, 0.02), (0.10, 0.02), (0.22, 0.12)], 8)), color="ink", width=0.6)
    c.path(q(sh.spline([(-0.12, -0.10), (0.0, -0.06), (0.12, -0.10)], 8)), color="ink", width=0.6)
    for m in (-1, 1):
        c.circle(q([(0.17 * m, 0.39)])[0], 0.030, n=20, fill="ink", color="ink", width=0.4)


@figure("f6-11-opening-plate", size=(W, H), aspect="equal",
        alt="On the left a tilted cup lets dice fall on a table, twelve in all, and a shore crab sits beside them. Below stands 26,306 throws. On the right stands a computer whose screen shows the numbers 6 4 6 6 2 and 6 1 4 2 2, with the words no hand, one rule "
            "below it. A large question mark stands between the two.")
def plate(c):
    c.view(0, W, 0, H)
    # the table
    c.polygon(rect(0.10, 0.56, 3.00, 0.68), fill=tint("membrane", 0.55), color="ink", width=1.0)
    # the cup, its mouth to the lower right
    q = put(0.82, 2.40, 1.0, -58)
    c.polygon(q([(-0.30, -0.36), (0.30, -0.36), (0.38, 0.40), (-0.38, 0.40)]), fill=tint("accent", 0.70), color="ink", width=1.2)
    c.polygon(q(np.stack([0.38 * np.cos(np.linspace(0, 6.283, 40)), 0.40 + 0.11 * np.sin(np.linspace(0, 6.283, 40))], axis=1)), fill=tint("ink", 0.35), color="ink", width=1.1)
    c.path(q([(-0.32, -0.20), (0.32, -0.20)]), color="ink", width=0.7)
    for x, y, n, angle in FALL:
        die(c, x, y, n, 0.24, angle)
    for i, (x, n) in enumerate(LAND):
        die(c, x, 0.68 + (0.13 if i < 6 else 0.39), n, 0.25, 0.01)
    crab(c, 2.53, 0.90, 0.40)
    head(c, 1.50, 0.33, "26,306 throws")
    say(c, 1.50, 0.12, "by hand, in 1894")
    c.text((2.62, 2.10), r"\Huge\textbf{?}", pos="center", color="accent")
    screen(c, 4.18, 1.72, 1.62, 1.02)
    code(c, 4.18, 1.95, "6 4 6 6 2")
    code(c, 4.18, 1.70, "6 1 4 2 2")
    c.polygon(rect(3.52, 1.42, 3.58, 1.54), fill="ink", color=None)
    c.polygon(rect(3.24, 0.56, 5.18, 0.68), fill=tint("membrane", 0.55), color="ink", width=1.0)
    c.polygon([(3.60, 0.68), (4.76, 0.68), (4.66, 0.80), (3.70, 0.80)], fill=GLASS, color="ink", width=0.9)
    head(c, 4.20, 0.33, "no hand")
    say(c, 4.20, 0.12, "one rule")
