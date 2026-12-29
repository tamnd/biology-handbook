"""M1, Chapter 6, fig:m1-06-melting (section 5). The share of open chains against the temperature, and what the middle of the curve means."""

import numpy as np

from _m1_06 import MELT, Plot, beads, head, hexagon, inch, lead, say, share_open, w, wander
from bhb.figlib import figure

W, H = w(1), 3.1


@figure("m1-06-melting", size=(W, H), aspect="equal",
        alt="Left: the share of open chains from 0 to 100 percent against the temperature from 0 to 80 degrees Celsius. Three curves in the shape of an S pass 50 percent at 27, 43 and 62 "
            "degrees. The curve at the right, for the chain with all four bridges, is the steepest. Right: at 62 degrees two compact chains lie beside two open chains, and this "
            "is what is found. Below, under the words not found, four chains are all half open.")
def melting(c):
    inch(c)
    c.view(0, W, 0, H)
    f = Plot(c, (0.46, 0.52, 3.16, 2.62), (0, 80), (0, 1))
    f.frame([(k, str(k)) for k in range(0, 81, 20)], [(k / 100, str(k)) for k in (0, 25, 50, 75, 100)], over=0.14)
    c.path([f(0, 0.5), f(80, 0.5)], color="light", width=0.7)
    t = np.linspace(0, 80, 260)
    for (tm, heat), col, dash in zip(MELT.values(), ("series1", "series2", "series3"), ("solid", "dashed", "dash dot"), strict=True):
        c.path([f(a, b) for a, b in zip(t, share_open(t, tm, heat), strict=True)], color=col, width=2.0, dash=dash)
        c.circle(f(tm, 0.5), 0.045, fill=col, color="white", width=0.6)
    say(c, 0.02, H - 0.12, r"open chains in \%", pos="right")
    say(c, f(40, 0)[0], 0.13, "temperature in °C")
    x, s, r = 4.32, 0.088, 0.031
    lead(c, (f(62.1, 0.5)[0] + 0.08, f(0, 0.5)[1] + 0.03), (3.42, 2.20))
    c.rounded_rect(3.44, 1.62, W - 0.02, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
    c.rounded_rect(3.44, 0.02, W - 0.02, 1.50, 0.08, color="muted", width=0.8, fill="white")
    head(c, x, H - 0.17, "found at 62 °C")
    head(c, x, 1.34, "not found")
    beads(c, hexagon((3.80, 2.48), s), r, width=1.1)
    beads(c, hexagon((4.80, 1.98), s), r, width=1.1)
    beads(c, wander((4.72, 2.50), s, 5, bend=0.9, box=(9.0, 4.0)), r, width=1.1)
    beads(c, wander((3.94, 1.96), s, 8, bend=0.9, box=(8.2, 3.8)), r, width=1.1)
    for u, v, ways in ((3.76, 0.80, (70, 95, 60, 20, -10, -40)), (4.56, 0.80, (50, 80, 100, 60, 20, 0)), (3.92, 0.24, (60, 40, 20, 0, -20, 0)), (4.70, 0.24, (80, 70, 50, 10, -20, -50))):
        p = hexagon((0, 0), s)[:13]
        for a in np.radians(ways):
            p = np.vstack([p, p[-1] + s * np.array([np.cos(a), np.sin(a)])])
        beads(c, p + [u, v], r, width=1.1)
