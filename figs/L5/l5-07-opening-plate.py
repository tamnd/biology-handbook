"""L5, Chapter 7, fig:l5-07-opening-plate (index.md). A street in the first light: birds that are seen as dark shapes and one
that is heard from a tree. The words of the call after the page on the common tailorbird. Our own drawing, not to scale."""

import numpy as np

from _l5_07 import DARK, GREEN, PALE, WOOD, lines, oval, put, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.1


@figure("l5-07-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a street before sunrise. On the left a window with a notebook on the sill. In the middle a tree"
            " with a thick crown. Out of the crown come three curved lines and the words cheeup, cheeup, cheeup in red, but"
            " no bird is to be seen. On a wire sit two small dark birds, one with a crest, and on a roof on the right a"
            " larger one with a long tail. Labels read heard, and seen.")
def plate(c):
    c.view(0, W, 0, H)
    ground = 0.32
    # the houses on the right, pale, with a roof
    c.polygon([(4.02, ground), (5.29, ground), (5.29, 1.72), (4.02, 1.72)], fill=PALE, color=None)
    c.polygon([(3.86, 1.72), (5.29, 1.72), (5.29, 1.86), (4.02, 1.86)], fill=tint("ink", 0.45), color="ink", width=0.7)
    for x in (4.3, 4.85):
        c.polygon([(x, 0.95), (x + 0.28, 0.95), (x + 0.28, 1.4), (x, 1.4)], fill="white", color="muted", width=0.7)
    # the wall and the window on the left
    c.polygon([(0, ground), (1.32, ground), (1.32, H - 0.02), (0, H - 0.02)], fill=PALE, color=None)
    c.polygon([(0.2, 1.0), (1.1, 1.0), (1.1, 2.6), (0.2, 2.6)], fill=tint("accent", 0.9), color="ink", width=1.0)
    c.segment((0.65, 1.0), (0.65, 2.6), color="ink", width=0.8)
    c.polygon([(0.1, 0.9), (1.4, 0.9), (1.4, 1.0), (0.1, 1.0)], fill=tint(WOOD, 0.3), color="ink", width=0.8)
    c.polygon([(0.72, 1.0), (1.3, 1.0), (1.36, 1.07), (0.78, 1.07)], fill="white", color="ink", width=0.8)
    c.segment((1.02, 1.09), (1.32, 1.2), color="ink", width=1.6)
    # ground
    c.segment((0, ground), (W, ground), color="ink", width=0.9)
    # the tree
    trunk = sh.spline([(2.36, ground), (2.45, 0.42), (2.48, 0.8), (2.47, 1.3)], 8)
    right = sh.spline([(2.62, 1.3), (2.63, 0.8), (2.67, 0.42), (2.76, ground)], 8)
    c.polygon(np.concatenate([trunk, right]), fill=tint(WOOD, 0.2), color="ink", width=0.8)
    rs = sh.rng("l5-07", "crown")
    crown = sh.union([oval(2.1, 1.55, 0.42, 0.34), oval(2.62, 1.85, 0.58, 0.5), oval(3.05, 1.5, 0.42, 0.36), oval(2.55, 1.4, 0.6, 0.32)], 0.02, 1.5, step=0.05)
    crown = crown + rs.normal(0, 0.012, crown.shape)
    c.polygon(crown, fill=tint(GREEN, 0.25), color="ink", width=0.8)
    for _ in range(150):
        x, y = rs.uniform(1.7, 3.45), rs.uniform(1.1, 2.33)
        leaf = sh.place(sh.spline([(-0.06, 0), (0, 0.022), (0.06, 0), (0, -0.022)], 4, closed=True), (x, y), rs.uniform(0, 180))
        if sh.inside(crown, leaf).all():
            c.polygon(leaf, fill=tint(GREEN, float(rs.uniform(0.0, 0.5))), color=None)
    # the call
    for r in (0.16, 0.26, 0.36):
        t = np.radians(np.linspace(118, 176, 16))
        c.path(np.stack([2.12 + r * np.cos(t), 2.02 + r * np.sin(t)], axis=1), color="accent", width=1.3)
    c.text((2.35, 2.78), r"\strut cheeup, cheeup, cheeup", color="accent")
    c.text((2.35, 2.56), r"\strut heard", color="mutedtext")
    # the wire with two birds
    c.spline([(3.5, 2.42), (4.3, 2.34), (5.29, 2.44)], color="ink", width=0.8)
    put(c, "sparrow", 4.02, 2.36, 0.42).shadow(DARK)
    put(c, "bulbul", 4.72, 2.365, 0.52, flip=True).shadow(DARK)
    put(c, "dove", 4.6, 1.86, 0.72, flip=True).shadow(DARK)
    c.text((4.32, 2.9), r"\strut seen", color="mutedtext")
