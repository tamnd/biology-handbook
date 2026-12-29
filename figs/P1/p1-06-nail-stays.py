"""P1, Chapter 6, fig:p1-06-nail-stays (section 4). A sign on a trunk does not climb."""

from _p1_06 import GREEN, GREY, child, lead, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
G = 0.36
CH = 0.42
EYE = G + 0.875 * CH


def crown(c, x, y, a, b, seed):
    c.polygon(sh.blob(a, b, rough=0.07, rs=sh.rng("crown", seed), n=70, modes=(6, 10)) + [x, y], fill=GREEN, color="ink", width=0.9)


def sign(c, x):
    c.rounded_rect(x - 0.075, EYE - 0.045, x + 0.075, EYE + 0.045, 0.01, fill="white", color="ink", width=0.9)
    c.circle((x, EYE + 0.022), 0.011, fill="ink", color=None)


@figure("p1-06-nail-stays", size=(W, H), aspect="equal",
        alt="The same tree twice on one ground line. Left: a young thin tree with a small sign on its trunk at the height of a child's eyes, and the child beside it. Right: thirty years later the tree is three times as tall with a thick "
            "trunk. A dashed line joins the two signs: they are at the same height. The first branch is a dead stump at its old height.")
def nail(c):
    c.view(0, W, 0, H)
    c.segment((0.1, G), (W - 0.1, G), color="ink", width=1.2)
    # the young tree: one inch high, its first branch at 0.62
    x = 1.25
    b = G + 0.55
    c.polygon([(x - 0.030, G), (x + 0.030, G), (x + 0.015, G + 0.85), (x - 0.015, G + 0.85)], fill=GREY, color="ink", width=0.8)
    c.spline([(x, b), (x + 0.12, b + 0.05), (x + 0.24, b + 0.12)], color="ink", width=1.6, cap="round")
    crown(c, x, G + 0.80, 0.17, 0.20, 1)
    crown(c, x + 0.28, b + 0.14, 0.11, 0.08, 2)
    child(c, x - 0.42, G, CH, face=1)
    # the old tree: three inches high
    z = 3.72
    trunk = [(z - 0.30, G), (z - 0.21, G + 0.12), (z - 0.18, G + 0.5), (z - 0.15, G + 1.3), (z - 0.08, G + 2.1), (z + 0.08, G + 2.1), (z + 0.15, G + 1.3), (z + 0.18, G + 0.5), (z + 0.21, G + 0.12), (z + 0.30, G)]
    for s, y0 in ((-1, G + 1.20), (1, G + 1.32)):
        c.spline([(z + s * 0.08, y0), (z + s * 0.35, y0 + 0.26), (z + s * 0.55, y0 + 0.55)], color=GREY, width=6, cap="round")
    c.polygon([(z + 0.13, b - 0.045), (z + 0.30, b + 0.02), (z + 0.33, b + 0.05), (z + 0.29, b + 0.10), (z + 0.13, b + 0.05)], fill="white", color="ink", width=0.9)
    c.polygon(sh.spline(trunk[:5], 8).tolist() + sh.spline(trunk[5:], 8).tolist(), fill=GREY, color="ink", width=0.9)
    crown(c, z, G + 2.10, 0.88, 0.86, 3)
    # the dashed line and the signs
    c.segment((x + 0.11, EYE), (z - 0.11, EYE), color="ink", width=0.9, dash="dashed")
    sign(c, x)
    sign(c, z)
    say(c, (x + z) / 2 + 0.38, EYE + 0.14, "the same height")
    say(c, z + 0.62, b + 0.05, "dead stump", pos="right")
    lead(c, (z + 0.60, b + 0.05), (z + 0.37, b + 0.05))
    say(c, x + 0.62, b + 0.20, "first branch", pos="right")
    lead(c, (x + 0.60, b + 0.20), (x + 0.42, b + 0.15))
    say(c, x, 0.16, "year 1")
    say(c, z, 0.16, "year 31")
