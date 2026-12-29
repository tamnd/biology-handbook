"""F7, Chapter 10, fig:f7-10-opening-plate. One gene in a cell, many copies in bacteria, and the light in a worm."""

import math

import numpy as np
from _f7_10 import BLUE, CELL, CODE, DARK, GLOW, LINE, Worm, colony, dish, inch, lines, ring, rod, spread, touch  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure(
    "f7-10-opening-plate",
    size=(5.29, 3.6),
    alt=(
        "Above, three drawings joined by arrows. Left, a round yeast cell with a tangled grey thread in its nucleus and one short blue piece in the thread. Middle, a rod-shaped "
        "bacterium with five small rings, each with a blue piece. Right, a round dish with many small colonies. Below, a dark field with a worm on its side; "
        "a few cells in it shine green, and long thin green fibres run from them along the body."
    ))
def opening_plate(c):
    inch(c, 5.29, 3.6)
    # the yeast cell
    x, y = 0.86, 2.75
    c.circle((x, y), 0.68, fill=CELL, color="ink", width=1.4)
    c.circle((x - 0.05, y), 0.44, fill="white", color="ink", width=0.9)
    rng = np.random.default_rng(12)
    t = np.linspace(0, 1, 420)
    u = sum(rng.uniform(0.4, 1) * np.sin(2 * math.pi * (k * t + rng.uniform())) for k in range(2, 11))
    v = sum(rng.uniform(0.4, 1) * np.sin(2 * math.pi * (k * t + rng.uniform())) for k in range(2, 11))
    m = np.hypot(u, v)
    q = 0.37 * np.tanh(m / 2.2) / m
    pts = np.stack([x - 0.05 + q * u, y + q * v], axis=1)
    c.path(pts, color=LINE, width=0.8)
    c.path(pts[197:207], color=BLUE, width=3.4)
    # the bacterium with its rings
    c.arrow((1.66, y), (1.98, y), width=1.6)
    rod(c, 2.78, y, 1.44, 0.78, width=1.4)
    for px, py in ((2.36, 0.12), (2.62, -0.18), (2.82, 0.17), (3.06, -0.16), (3.24, 0.12)):
        ring(c, px, y + py, 0.12, insert=1, w=0.05, width=1.4, mark=False, start=False)
    c.arrow((3.6, y), (3.92, y), width=1.6)
    dish(c, 4.56, y, 0.58)
    for p in spread(26, 0.45, 5, 0.12):
        colony(c, 4.56 + p[0], y + p[1], 0.036)
    lines(c, (0.86, 1.86), "one gene")
    lines(c, (2.78, 1.86), "many copies")
    lines(c, (4.56, 1.86), "many cells")
    # the worm
    c.rounded_rect(0.08, 0.08, 5.21, 1.6, 0.05, fill=DARK, color="ink", width=1.0, layer=BACK)
    w = Worm(c, 2.62, 0.84, 4.7, fat=0.078, fill="#2A3A33", color="#8CA396", dark=True)
    touch(w, 0.055, GLOW, 1.6, edge=GLOW)
