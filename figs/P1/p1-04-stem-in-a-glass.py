"""P1, Chapter 4, fig:p1-04-stem-in-a-glass (section 5). A piece of water spinach with a node and one without; a potato and a sweet potato."""

import math

import numpy as np

from _p1_04 import LEAF, STEM, WOOD, blade, glass, lead, leafy, line, oval, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
VW, VH = 2.60, 2.56


@figure("p1-04-stem-in-a-glass", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a: two glasses of water. In the left glass stands a hollow stem of water spinach with a node under water, and thin white roots come out at the node. A small "
            "shoot grows from the node above the water. In the right glass stands a piece of the same length cut from between two nodes, without roots and without a "
            "shoot. Panel b: a potato with four eyes, each a small arc with a dot above it, and a sweet potato, pointed at both ends, with thin side roots and no eyes.")
def pieces(a, b):
    a.view(0, VW, 0, VH)
    for x in (0.62, 1.94):
        glass(a, x - 0.42, x + 0.42, 0.14, 1.34, 1.02)
    # with a node under water, and a second one above it
    x = 0.62
    for k, u in enumerate((-0.30, -0.20, -0.10, 0.10, 0.20, 0.30)):
        m = 1 if u > 0 else -1
        q = [(x + m * 0.06, 0.62), (x + u * 0.8, 0.52 + 0.03 * (k % 2)), (x + u, 0.36 - 0.04 * (k % 3))]
        line(a, *q, color="ink", width=2.0)
        line(a, *q, color="white", width=1.0)
    rod(a, [(x, 0.28), (x, 1.0), (x, 1.88)], 0.15, fill=STEM)
    for y in (0.62, 1.50):
        a.rounded_rect(x - 0.095, y - 0.035, x + 0.095, y + 0.035, 0.03, fill=LEAF, color="ink", width=0.8)
    leafy(a, x + 0.07, 1.54, 0.54, 36, pairs=1)
    x = 1.94
    rod(a, [(x, 0.28), (x, 1.0), (x, 1.88)], 0.15, fill=STEM)
    for u in (0.62, 1.94):
        a.polygon(oval(u, 1.945, 0.075, 0.028), fill="white", color="ink", width=0.9)
    say(a, 1.28, 0.62, "node")
    lead(a, (1.10, 0.62), (0.73, 0.62))
    say(a, 0.62, 2.42, "with a node")
    say(a, 1.94, 2.42, "without")
    a.caption = "two pieces of water spinach"
    b.view(0, VW, 0, VH)
    skin = tint("series2", 0.78)
    p = sh.place(sh.blob(0.80, 0.44, 0.05, np.random.RandomState(3), n=60, power=2.3), (0.92, 1.72), 4)
    b.polygon(p, fill=skin, color="ink", width=1.0)
    for x, y, g in ((0.42, 1.78, 20), (0.78, 1.52, 8), (1.10, 1.90, -4), (1.44, 1.66, -24)):
        q = lambda pts: sh.place(pts, (x, y), g)
        b.path(q([(0.13 * math.cos(t), 0.05 + 0.10 * math.sin(t)) for t in np.linspace(1.1 * math.pi, 1.9 * math.pi, 24)]), color="ink", width=1.2)
        b.circle(q([(0.0, 0.03)])[0], 0.034, fill=LEAF, color="ink", width=0.7)
    say(b, 0.62, 2.44, "potato")
    say(b, 2.12, 2.20, "eye")
    lead(b, (1.99, 2.14), (1.49, 1.72))
    s = sh.spline([(0.30, 0.66), (0.50, 0.62), (0.80, 0.48), (1.30, 0.42), (1.80, 0.52), (2.12, 0.66), (2.38, 0.74), (2.10, 0.80), (1.80, 0.92), (1.30, 0.98), (0.80, 0.90), (0.50, 0.74)], 8, closed=True)
    b.polygon(s, fill=tint("rna", 0.74), color="ink", width=1.0)
    for x, y, dx, dy in ((0.72, 0.52, -0.08, -0.22), (1.12, 0.45, 0.05, -0.26), (1.62, 0.48, 0.02, -0.25), (2.02, 0.62, 0.12, -0.20), (1.05, 0.95, 0.08, 0.17), (1.62, 0.95, 0.10, 0.17)):
        line(b, (x, y), (x + dx * 0.4 + 0.02, y + dy * 0.5), (x + dx, y + dy), width=0.9)
    say(b, 0.46, 1.10, "sweet potato")
    b.caption = "a stem and a root"
    _ = WOOD, blade
