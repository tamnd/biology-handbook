"""A1, Chapter 8, fig:a1-08-shell-and-clam (section 7). Where the mirror stands in a lamp shell and in a clam."""

import numpy as np

from _a1_08 import PALE, SHADE, clam_side, head, lamp_above, lead, say, valve_side, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
S = 1.30


def mirror(c, p, q):
    c.path([p, q], color="accent", width=1.8, dash="dashed")


@figure("a1-08-shell-and-clam", size=(W, H), aspect="equal",
        alt="Four drawings in two rows. Top row, a lamp shell. From above: the shell has a pointed hind end with a hole and a stalk, and a dashed mirror line runs "
            "down its middle, with like halves on both sides. From the side: a large lower valve and a small upper valve, no mirror between them. Bottom row, a "
            "clam. From the side: one valve with its beak bent to one side, and no mirror line across it. From the end: two equal valves, with a dashed mirror "
            "line between them.")
def shells(c):
    c.view(0, W, 0, H)
    ya, yb = 2.68, 0.88
    head(c, 0.02, H - 0.12, "Lamp shell", pos="right")
    head(c, 0.02, 1.68, "Clam", pos="right")
    # lamp shell from above
    x = 1.42
    c.path([(x - 1.02, ya - 0.06), (x - 0.80, ya + 0.02), (x - 0.60, ya)], color="ink", width=4.2)
    c.path([(x - 1.02, ya - 0.06), (x - 0.80, ya + 0.02), (x - 0.60, ya)], color="white", width=2.6)
    o = lamp_above(S)
    c.polygon(o + [x, ya], fill=PALE, color="ink", width=1.1)
    for k in (0.78, 0.55):
        c.polygon(np.stack([(o[:, 0] + 0.5 * S) * k - 0.5 * S + 0.02, o[:, 1] * k], axis=1) + [x, ya], fill=None, color="ink", width=0.5)
    c.circle((x - 0.575, ya), 0.055, fill="white", color="ink", width=0.9)
    mirror(c, (x - 0.50, ya), (x + 0.78, ya))
    say(c, x + 0.80, ya, "mirror", pos="right")
    say(c, 0.02, ya + 0.36, "hole", pos="right")
    lead(c, (0.36, ya + 0.32), (x - 0.60, ya + 0.04))
    say(c, 0.02, ya - 0.34, "stalk", pos="right")
    lead(c, (0.40, ya - 0.28), (x - 0.88, ya - 0.05))
    say(c, x, ya - 0.70, "from above")
    # lamp shell from the side
    x = 4.02
    c.path([(x - 0.98, ya - 0.06), (x - 0.78, ya + 0.0), (x - 0.58, ya + 0.0)], color="ink", width=4.2)
    c.path([(x - 0.98, ya - 0.06), (x - 0.78, ya + 0.0), (x - 0.58, ya + 0.0)], color="white", width=2.6)
    low = sh.spline([(-0.50, 0.10), (-0.52, 0.02), (-0.42, -0.14), (-0.15, -0.29), (0.14, -0.27), (0.38, -0.13), (0.50, 0.0), (0.36, 0.02), (-0.30, 0.02)], 8, closed=True) * S
    c.polygon(low + [x, ya], fill=PALE, color="ink", width=1.1)
    c.polygon(valve_side(1, 0.17, S * 0.90) + [x + 0.05, ya + 0.02], fill=SHADE, color="ink", width=1.1)
    say(c, x + 0.10, ya + 0.42, "small valve")
    say(c, x + 0.10, ya - 0.50, "large valve")
    say(c, x + 0.10, ya - 0.70, "from the side")
    # clam from the side
    x = 1.42
    o = clam_side(S)
    c.polygon(o + [x, yb], fill=PALE, color="ink", width=1.1)
    b = np.array([-0.14, 0.33]) * S
    for k in (0.80, 0.58, 0.36):
        c.polygon((o - b) * k + b + [x, yb], fill=None, color="ink", width=0.5)
    say(c, 0.02, yb + 0.44, "beak", pos="right")
    lead(c, (0.56, yb + 0.44), (x - 0.22, yb + 0.43))
    say(c, x, yb - 0.72, "from the side")
    # clam from the end
    x = 4.02
    for m, f in ((1, PALE), (-1, PALE)):
        v = sh.spline([(0.0, -0.36), (0.13, -0.24), (0.24, -0.02), (0.22, 0.18), (0.11, 0.32), (0.03, 0.34), (0.05, 0.27), (0.0, 0.25)], 8) * S
        c.polygon(v * [m, 1] + [x, yb], fill=f, color="ink", width=1.1)
        for k in (0.72, 0.42):
            u = sh.spline([(0.02 + 0.0 * k, -0.30 * k), (0.13 * (1 + 0.35 * (1 - k)), -0.18 * k + 0.05), (0.21 * (0.72 + 0.28 * k), 0.10), (0.10, 0.28)], 6) * S
            c.path(u * [m, 1] + [x, yb], color="ink", width=0.5)
    mirror(c, (x, yb - 0.56), (x, yb + 0.66))
    say(c, x + 0.10, yb + 0.62, "mirror", pos="right")
    say(c, x - 0.36, yb, "valve", pos="left")
    say(c, x + 0.36, yb, "valve", pos="right")
    say(c, x, yb - 0.72, "from the end")
