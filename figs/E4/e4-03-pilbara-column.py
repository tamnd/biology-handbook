"""E4, Chapter 3, fig:e4-03-pilbara-column (02-cones-at-strelley-pool.md). The rocks of the chapter in the Pilbara, the oldest at
the bottom. Ages after Allwood and co-workers (2007), Schopf (1993) and the sources of section 3. Thicknesses not to scale."""

import numpy as np

from _e4_03 import CODE, LAVA, SAND, SAND_PALE, STONE_PALE, cone_row, curve, dome, rect, say, spots, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.95), 3.5
X0, X1 = 1.95, 3.15
BEDS = [  # bottom, top, fill, name lines, age
    (0.12, 0.66, SAND, ["Dresser Formation"], "about 3,480"),
    (0.66, 1.8, LAVA, ["Apex Basalt", "with a thin chert"], "about 3,465"),
    (1.8, 2.26, tint("accent", 0.72), ["Panorama Formation,", "volcanic rock"], "3,459 to 3,426"),
    (2.26, 2.78, SAND_PALE, ["Strelley Pool", "Formation"], "3,430 to 3,350"),
    (2.78, 3.16, LAVA, ["Euro Basalt,", "lava"], "3,363 to 3,346"),
]


@figure("e4-03-pilbara-column", size=(W, H), aspect="equal",
        alt="A column of rock layers, the oldest at the bottom: Dresser Formation with domes, lava, Apex Basalt with a thin chert and a thread, lava, Panorama Formation,"
            " Strelley Pool Formation with cones, and Euro Basalt, with their ages in millions of years.")
def column(c):
    c.view(0, W, 0, H)
    r = np.random.RandomState(2)
    for y0, y1, fill, name, age in BEDS:
        c.polygon(rect(X0, y0, X1, y1), fill=fill, color=None)
        if fill == LAVA:
            for k in range(int((y1 - y0) / 0.09)):
                for x in np.arange(X0 + 0.09, X1 - 0.05, 0.17):
                    q = (x + r.uniform(-0.03, 0.03), y0 + 0.07 + 0.09 * k)
                    if not (1.12 < q[1] < 1.38 and y0 == 0.66):
                        c.circle(q, 0.012, fill="white", color=None, n=12)
        if fill == tint("accent", 0.72):
            spots(c, [(r.uniform(X0 + 0.04, X1 - 0.04), r.uniform(y0 + 0.04, y1 - 0.04)) for _ in range(90)], 0.007)
        m = (y0 + y1) / 2
        if name:
            say(c, X1 + 0.12, m + (0.08 if len(name) == 2 else 0), name, pos="right")
            say(c, X0 - 0.12, m, age, pos="left")
    # the shapes
    x = (X0 + X1) / 2
    for q, a in ((x - 0.36, 0.17), (x + 0.02, 0.2), (x + 0.4, 0.15)):
        dome(c, q, 0.24, a, 0.24, layers=4, fill=SAND_PALE, width=0.8)
    c.segment((X0, 0.24), (X1, 0.24), color="ink", width=0.5)
    cone_row(c, X0, X1, 2.34, [(x - 0.4, 0.17, 0.13), (x, 0.17, 0.13), (x + 0.4, 0.17, 0.13)], layers=4, step=0.045, fill=SAND)
    c.polygon(rect(X0, 1.16, X1, 1.34), fill="white", color="ink", width=0.5)
    c.path(curve([(x - 0.3, 1.23), (x - 0.12, 1.28), (x + 0.02, 1.22), (x + 0.14, 1.26)]), color="ink", width=1.8)
    c.text((x + 0.32, 1.25), "?", color="accent")
    for y0, y1, *_ in BEDS:
        c.segment((X0, y0), (X1, y0), color="ink", width=0.8)
    c.path([(X0, 0.12), (X0, 3.16), (X1, 3.16), (X1, 0.12), (X0, 0.12)], color="ink", width=1.1)
    say(c, X0 - 0.12, 3.34, "million years", pos="left", color="mutedtext")
    c.path([(0.2, 0.3), (0.2, 2.95)], color="muted", width=1.0, arrow="->")
    say(c, 0.08, 0.14, "oldest", pos="right", color="mutedtext")
    say(c, 0.08, 3.08, "youngest", pos="right", color="mutedtext")
