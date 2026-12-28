"""A1, Chapter 7, fig:a1-07-clam-water (03). The way of the water through a mussel, and a cut through its gill."""

import numpy as np

from _a1_07 import CODE, MIDDLE, OUTER, SHELL, head, lead, line, muscle, oval, put, say, shrink, smooth, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 2           # one drawing for each step of mech:a1-07-gill-filter
W, H = w(1), 2.75


@figure("a1-07-clam-water", size=(W, H), aspect="equal",
        alt="On the left a mussel with one valve taken away, held to a rock by threads. Water with black dots enters below through the open edge of the mantle, passes the "
            "large gill and leaves above without dots. A small foot lies in front of the gill. On the right a cut through the gill, shaped like the letter W on both sides of "
            "the foot. Arrows show water that passes between the threads of the gill from the outside to the space above it; the dots stay on the gill.")
def clam_water(c):
    c.view(0, W, 0, H)
    q = put(1.62, 1.42, 1.0)
    out = smooth([(-1.22, -0.36), (-0.95, 0.02), (-0.42, 0.44), (0.30, 0.62), (0.92, 0.42), (1.16, 0.0), (0.98, -0.42), (0.45, -0.60), (-0.35, -0.58), (-1.0, -0.56)])
    c.polygon(q([(-1.45, -0.85), (-1.42, -0.98), (0.2, -0.98), (0.1, -0.84), (-0.5, -0.80), (-1.0, -0.84)]), fill=SHELL, color=None)
    for u in (-1.02, -0.86, -0.70, -0.54):
        line(c, *q([(-0.55, -0.40), (-0.70 + (u + 0.78) * 0.4, -0.62), (u, -0.83)]), color="ink", width=0.8)
    c.polygon(q(out), fill=SHELL, color="ink", width=0.8)
    c.polygon(q(shrink(out, 0.06)), fill=OUTER, color="ink", width=0.5)
    c.polygon(q(shrink(out, 0.15)), fill="white", color="ink", width=0.4)
    c.polygon(q(smooth([(-0.92, -0.32), (-0.45, 0.16), (0.10, 0.36), (0.52, 0.36), (0.56, 0.22), (0.10, 0.14), (-0.40, -0.04), (-0.76, -0.36)])), fill=OUTER, color="ink", width=0.5)
    muscle(c, q(smooth([(-0.44, -0.04), (-0.60, -0.30), (-0.70, -0.44), (-0.52, -0.46), (-0.36, -0.30), (-0.24, 0.0)])), step=0.065)
    gill = smooth([(-0.40, -0.02), (0.10, 0.15), (0.66, 0.24), (0.88, 0.06), (0.62, -0.22), (0.12, -0.32), (-0.30, -0.24)])
    c.polygon(q(gill), fill="white", color="series1", width=1.0)
    for u in np.linspace(-0.32, 0.80, 21):
        hit = [y for y in np.linspace(-0.5, 0.5, 200) if sh.inside(gill, np.array([(u, y)]))[0]]
        if hit:
            c.segment(*q([(u, min(hit)), (u, max(hit))]), color="series1", width=0.6)
    for x, y in [(0.62, -0.70), (0.50, -0.78), (0.72, -0.82), (0.96, -0.68), (1.10, -0.76), (0.58, -0.92), (0.80, -0.96), (1.16, -0.90), (0.40, -0.92), (1.02, -0.97), (1.28, -0.74)] + [(0.10, -0.375), (0.22, -0.40), (0.36, -0.375), (0.50, -0.36), (0.62, -0.30)]:
        c.circle(q([(x, y)])[0], 0.022, fill="ink", color=None)
    c.arrow(q([(1.00, -0.86)])[0], q([(0.66, -0.42)])[0], width=2.2)
    c.arrow(q([(0.86, 0.32)])[0], q([(1.38, 0.62)])[0], width=2.2)
    say(c, 0.62, 2.35, "gill", pos="left")
    lead(c, (0.64, 2.33), q([(0.0, 0.03)])[0])
    say(c, 0.40, 1.75, "foot", pos="left")
    lead(c, (0.42, 1.73), q([(-0.50, -0.20)])[0])
    say(c, 0.20, 0.22, "threads to the rock", pos="right")
    say(c, 3.10, 2.35, "water out", pos="center")
    say(c, 2.60, 0.22, "water with algae", pos="center")
    # the cut
    x0, y0 = 4.40, 1.42
    head(c, x0, 2.62, "a cut through the gill")
    c.polygon(oval(x0, y0 - 0.02, 0.80, 0.94), fill=SHELL, color="ink", width=0.8)
    c.polygon(oval(x0, y0 - 0.02, 0.75, 0.89), fill=OUTER, color="ink", width=0.5)
    c.polygon(oval(x0, y0 - 0.02, 0.69, 0.83), fill="white", color="ink", width=0.4)
    c.polygon(smooth([(x0 - 0.17, y0 + 0.66), (x0, y0 + 0.72), (x0 + 0.17, y0 + 0.66), (x0 + 0.15, y0 + 0.36), (x0, y0 + 0.30), (x0 - 0.15, y0 + 0.36)]), fill=OUTER, color="ink", width=0.5)
    muscle(c, smooth([(x0 - 0.09, y0 + 0.34), (x0 - 0.10, y0 - 0.05), (x0, y0 - 0.20), (x0 + 0.10, y0 - 0.05), (x0 + 0.09, y0 + 0.34)]), step=0.065)
    for s in (-1, 1):
        for u0, v0, u1, v1 in ((0.15, 0.20, 0.23, -0.46), (0.25, -0.46, 0.33, 0.20), (0.33, 0.20, 0.41, 0.20), (0.41, 0.20, 0.48, -0.46), (0.50, -0.46, 0.57, 0.20)):
            c.segment((x0 + s * u0, y0 + v0), (x0 + s * u1, y0 + v1), color="series1", width=2.2, dash="dotted")
        c.arrow((x0 + s * 0.37, y0 - 0.60), (x0 + s * 0.37, y0 - 0.16), width=1.5)
        c.arrow((x0 + s * 0.35, y0 - 0.08), (x0 + s * 0.225, y0 - 0.08), width=1.0)
        c.arrow((x0 + s * 0.39, y0 - 0.08), (x0 + s * 0.505, y0 - 0.08), width=1.0)
        for u in (0.24, 0.49):
            c.arrow((x0 + s * u, y0 + 0.02), (x0 + s * u, y0 + 0.36), width=1.0)
        for u, v in ((0.33, -0.06), (0.32, -0.22), (0.42, -0.26), (0.445, -0.44), (0.29, -0.40), (0.30, -0.62), (0.45, -0.58), (0.14, -0.50)):
            c.circle((x0 + s * u, y0 + v), 0.02, fill="ink", color=None)
    say(c, x0, 0.24, "water passes, algae stay")
