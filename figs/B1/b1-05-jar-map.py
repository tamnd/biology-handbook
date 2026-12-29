"""B1, Chapter 5, fig:b1-05-jar-map (section 1). The zones of the jar with the wedges of oxygen and sulfide and the ways to live."""

import numpy as np

from _b1_05 import BLACK, GREEN, PURPLE, RUST, TOP, WATER, head, jar, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.2


@figure("b1-05-jar-map", size=(W, H), aspect="equal",
        alt="A jar in the middle with five zones: green water, a thin pale layer with white threads, a rust zone, a purple and a green zone, and black mud at the "
            "bottom. On the left stand two wedges. That of oxygen is wide at the top, that of sulfide is wide at the bottom, and both end in a point near the top "
            "of the mud. Labels on the right: light and water, sulfide and oxygen, light and acids, light and sulfide, paper and sulfate.")
def jar_map(c):
    c.view(0, W, 0, H)
    x, wide = 2.62, 1.20
    foot = 0.10
    ys = jar(c, x, foot, wide, 2.72, [(0.80, BLACK), (0.36, GREEN), (0.36, PURPLE), (0.42, RUST), (0.18, TOP), (0.40, WATER)], room=0.07)
    x0, x1 = x - wide / 2, x + wide / 2
    rng = np.random.default_rng(2)
    for u in np.linspace(x0 + 0.07, x1 - 0.07, 21):
        s = rng.choice((-1, 1)) * 0.02
        c.spline([(u, ys[4] + 0.01), (u + s, ys[4] + 0.055), (u - s, ys[4] + 0.105), (u, ys[4] + 0.155)], color="white", width=1.1)
    # the wedges: oxygen from above, sulfide from below, with a short overlap in the layer of the threads
    a, b, d = 0.50, 1.42, 0.30
    mid = (ys[4] + ys[5]) / 2
    c.polygon([(a - d, ys[6]), (a + d, ys[6]), (a, ys[4])], fill="white", color="ink", width=1.1)
    c.polygon([(b - d, foot + 0.02), (b + d, foot + 0.02), (b, ys[5])], fill=tint("ink", 0.45), color="ink", width=1.1)
    head(c, a, ys[6] + 0.16, "oxygen")
    head(c, b, ys[5] + 0.16, "sulfide")
    c.path([(0.12, mid), (x0 - 0.04, mid)], color="muted", width=0.7, dash="dashed")
    names = ["paper and sulfate", "light and sulfide", None, "light and acids", "sulfide and oxygen", "light and water"]
    for k, name in enumerate(names):
        y = (ys[k] + ys[k + 1]) / 2
        if k == 1:
            c.path([(x1 + 0.08, ys[1] + 0.03), (x1 + 0.14, ys[1] + 0.03), (x1 + 0.14, ys[3] - 0.03), (x1 + 0.08, ys[3] - 0.03)], color="ink", width=0.7)
            y = ys[2]
            lead(c, (x1 + 0.14, y), (x1 + 0.26, y))
        elif name:
            lead(c, (x1 + 0.04, y), (x1 + 0.26, y))
        if name:
            say(c, x1 + 0.32, y, name, pos="right")
