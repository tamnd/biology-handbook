"""B1, Chapter 16, fig:b1-16-opening-plate (index.md). A breakfast for which microbes worked."""

import numpy as np

from _b1_16 import CHEESE, FAINT, PALE, WATER, cheese, loaf, pot, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.62
TOP = 1.02


def slice_(c, x, y, s, lean):
    p = sh.spline([(-0.36, 0.0), (-0.38, 0.30), (-0.44, 0.50), (-0.30, 0.68), (0.0, 0.73), (0.30, 0.68), (0.44, 0.50), (0.38, 0.30), (0.36, 0.0)], 6) * s
    p[:, 0] += lean * p[:, 1]
    c.polygon(p + np.array([x, y]), fill=tint("muted", 0.70), color="ink", width=1.0)
    q = p * 0.86 + np.array([0.02 * s, 0.05 * s])
    c.polygon(q + np.array([x, y]), fill="white", color=None)
    rs = sh.rng("b1-16", f"crumb{x}")
    for _ in range(26):
        u, v = rs.uniform(-0.27, 0.27) * s, rs.uniform(0.08, 0.60) * s
        c.polygon(sh.blob(rs.uniform(0.012, 0.035) * s, rs.uniform(0.010, 0.022) * s, 0.1, rs=rs, n=10) + np.array([x + u + lean * v, y + v]), fill=CHEESE, color=None)


@figure("b1-16-opening-plate", size=(W, H), aspect="equal",
        alt="A breakfast table from the side with bread, a round cheese with a white rind, a pot of yoghurt, a glass of water and an insulin pen. Labels name the "
            "workers: baker's yeast under the bread, bacteria and moulds under the cheese, two kinds of bacteria under the yoghurt, microbes of sludge under the "
            "water, a cell with a human gene under the pen.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, TOP), (W - 0.02, TOP), (W - 0.02, H - 0.02), (0.02, H - 0.02)], fill=FAINT, color=None)
    c.polygon([(0.02, TOP - 0.22), (W - 0.02, TOP - 0.22), (W - 0.02, TOP + 0.30), (0.02, TOP + 0.30)], fill=tint("ink", 0.80), color=None)
    c.segment((0.02, TOP + 0.30), (W - 0.02, TOP + 0.30), color="ink", width=0.8)
    c.polygon([(0.02, TOP - 0.30), (W - 0.02, TOP - 0.30), (W - 0.02, TOP - 0.20), (0.02, TOP - 0.20)], fill=tint("ink", 0.45), color="ink", width=0.8)
    loaf(c, 0.66, TOP + 0.10, 1.10)
    slice_(c, 1.02, TOP - 0.02, 0.62, 0.10)
    slice_(c, 0.72, TOP - 0.10, 0.62, 0.06)
    cheese(c, 1.98, TOP - 0.06, 1.05, floor=tint("ink", 0.80))
    # yoghurt with a spoon
    pot(c, 3.02, TOP - 0.04, 0.66)
    c.path([(3.10, TOP + 0.58), (3.34, TOP + 1.18)], color=tint("ink", 0.30), width=3.4)
    c.polygon([(2.80, TOP + 0.16), (3.24, TOP + 0.16), (3.27, TOP + 0.40), (2.77, TOP + 0.40)], fill=PALE, color=None)
    # glass of water
    g = lambda u, v: (4.02 + u, TOP - 0.02 + v)
    c.polygon([g(-0.18, 0), g(0.18, 0), g(0.25, 0.92), g(-0.25, 0.92)], fill="white", color=None)
    c.polygon([g(-0.17, 0.05), g(0.17, 0.05), g(0.225, 0.68), g(-0.225, 0.68)], fill=WATER, color="ink", width=0.6)
    c.path([g(-0.25, 0.92), g(-0.18, 0), g(0.18, 0), g(0.25, 0.92)], color="ink", width=1.1)
    # insulin pen, lying
    q = lambda v: sh.place(v, (4.80, TOP + 0.05), 7, 1.0)
    c.polygon(q([(-0.42, -0.05), (0.16, -0.05), (0.16, 0.05), (-0.42, 0.05)]), fill="white", color="ink", width=1.0)
    c.polygon(q([(-0.42, -0.05), (-0.14, -0.05), (-0.14, 0.05), (-0.42, 0.05)]), fill="accent", color="ink", width=0.9)
    c.polygon(q([(0.16, -0.035), (0.30, -0.035), (0.30, 0.035), (0.16, 0.035)]), fill=tint("ink", 0.45), color="ink", width=0.9)
    c.polygon(q([(0.30, -0.055), (0.37, -0.055), (0.37, 0.055), (0.30, 0.055)]), fill=PALE, color="ink", width=0.9)
    c.polygon(q([(-0.06, -0.025), (0.08, -0.025), (0.08, 0.025), (-0.06, 0.025)]), fill=WATER, color="ink", width=0.6)
    for x, one, two in ((0.62, "baker's", "yeast"), (1.86, "bacteria", "and moulds"), (3.00, "two kinds", "of bacteria"), (3.98, "microbes", "of sludge"), (4.82, "a cell with a", "human gene")):
        say(c, x, 0.47, one)
        say(c, x, 0.27, two)
        c.path([(x, 0.60), (x, 0.70)], color="ink", width=0.8)
