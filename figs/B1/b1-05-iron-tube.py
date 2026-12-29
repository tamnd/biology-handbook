"""B1, Chapter 5, fig:b1-05-iron-tube (section 3). The gel tube with two gradients, and the idea of the two curves beside it."""

import numpy as np

from _b1_05 import RUST, lead, rod, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph
from bhb.figlib import tint

W, H = w(0.9), 3.1
BAND = 2.6
DEEP = 10.0


@figure("b1-05-iron-tube", size=(W, H), aspect="equal",
        alt="Left, a tube of gel with a dark plug of iron at the bottom. A rust-coloured band with small rods crosses the gel a little below the top. Right, a "
            "graph with depth on the vertical and amount on the horizontal axis. Oxygen falls from the top to zero at the band. Iron rises from zero at the band to "
            "the bottom. A dashed line joins the band with the place where the curves meet.")
def tube(c):
    c.view(0, W, 0, H)
    foot, top = 0.62, 2.56                     # the gel between the plug and the air
    f = ph.Frame(c, (0, 1.0), (DEEP, 0), box=(2.62, foot, 4.36, top))
    x0, x1 = 0.98, 1.66
    y = f(0, BAND)[1]
    c.polygon([(x0, foot), (x1, foot), (x1, top), (x0, top)], fill=tint("water", 0.88), color=None)
    c.rounded_rect(x0, 0.24, x1, foot, 0.12, fill=tint("ink", 0.25), color=None)
    c.polygon([(x0, foot - 0.14), (x1, foot - 0.14), (x1, foot), (x0, foot)], fill=tint("ink", 0.25), color=None)
    c.polygon([(x0, y - 0.13), (x1, y - 0.13), (x1, y + 0.13), (x0, y + 0.13)], fill=RUST, color=None)
    rng = np.random.default_rng(8)
    for k, u in enumerate(np.linspace(x0 + 0.08, x1 - 0.08, 6)):
        c.polygon(rod(u, y + (0.045 if k % 2 else -0.045), 0.12, 0.045, rng.uniform(-50, 50)), fill="white", color="ink", width=0.5)
    c.path([(x0, 2.92), (x0, 0.36), (x0 + 0.05, 0.27), (x0 + 0.14, 0.24), (x1 - 0.14, 0.24), (x1 - 0.05, 0.27), (x1, 0.36), (x1, 2.92)], color="ink", width=1.3)
    say(c, x0 - 0.16, 2.74, "air", pos="left")
    say(c, x0 - 0.16, y, "cells, rust", pos="left")
    say(c, x0 - 0.16, 1.24, "gel", pos="left")
    say(c, x0 - 0.16, 0.44, "iron", pos="left")
    for v in (2.74, y, 1.24, 0.44):
        lead(c, (x0 - 0.13, v), (x0 + (0.10 if v != y else -0.02), v))
    c.path([(x1 + 0.03, y), f(0, BAND)], color="muted", width=0.8, dash="dashed")
    # the axes: amount along the top, depth down
    c.arrow(f(0, 0), f(1, 0) + (0.12, 0), width=0.9)
    c.arrow(f(0, 0), f(0, DEEP) + (0, -0.18), width=0.9)
    say(c, 3.49, top + 0.18, "amount")
    say(c, 2.54, 1.24, "depth", pos="left")
    z = np.linspace(0, BAND + 0.5, 60)
    c.path(f.pts(0.80 * (1 - z / (BAND + 0.5)) ** 1.5, z), color="series1", width=1.8)
    z = np.linspace(BAND - 0.5, DEEP, 80)
    c.path(f.pts(0.86 * ((z - BAND + 0.5) / (DEEP - BAND + 0.5)) ** 1.25, z), color="series2", width=1.8)
    say(c, f(0.62, 0)[0], f(0, 1.5)[1], "oxygen", pos="right", color="series1")
    say(c, f(0.66, 0)[0], f(0, 6.2)[1], "iron", pos="right", color="series2")
