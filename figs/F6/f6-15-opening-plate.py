"""F6, Chapter 15, fig:f6-15-opening-plate (index.md). Two measurements of one penguin with the tilde between them."""

from _f6_15 import bag, code, penguin, ruler, scale, w
from bhb.figlib import figure

W, H = w(1), 3.00


@figure("f6-15-opening-plate", size=(W, H), aspect="equal",
        alt="On the left a cloth bag hangs from a spring scale, and a dashed outline shows the penguin in it. On the right a "
            "gentoo penguin stands beside an upright ruler, and two dashed lines mark the two ends of its flipper. Between "
            "the two pictures stands a large tilde. Under them the same three things stand as a formula of R: mass, "
            "tilde, flipper.")
def opening_plate(c):
    c.view(0, W, 0, H)
    scale(c, 0.95, 2.98, 1.12, 0.55)
    bag(c, 0.95, 1.77, 1.02)
    c.text((2.36, 1.55), r"\fontsize{66}{66}\selectfont$\boldsymbol{\sim}$", pos="center", color="accent")
    px, py, s = 4.10, 0.52, 2.36
    c.segment((3.10, py), (5.10, py), color="ink", width=1.0)
    penguin(c, "Gentoo", px, py, s)
    high, low, edge = py + 0.690 * s, py + 0.215 * s, px - 0.235 * s
    ruler(c, (edge, low), (edge, high), 0.20, 21, side=-1)
    for v in (high, low):
        c.segment((edge - 0.24, v), (px - 0.095 * s, v), color="accent", width=1.1, dash="dashed")
    code(c, 0.95, 0.22, "mass")
    code(c, 2.36, 0.22, r"\textasciitilde")
    code(c, 4.10, 0.22, "flipper")
