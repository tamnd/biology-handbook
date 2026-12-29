"""P1, Chapter 10, fig:p1-10-laser (05-a-tube-through-the-style.md). Four naked embryo sacs and a pollen tube."""

import numpy as np

from _p1_10 import ONE, ONE_PALE, TWO, cross, curve, loop, oval, tip_of, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.30
PW, PH = round((W - 0.2) / 2, 3), 1.28
Y = 0.56


def sac(c, dead):
    # the body of the ovule at the left, cut off by the frame
    c.polygon(np.vstack([[(0, 0.10)], curve([(0.0, 0.10), (0.40, 0.14), (0.66, 0.34), (0.72, Y - 0.17)], 30), curve([(0.72, Y + 0.17), (0.66, 0.80), (0.40, 1.00), (0.0, 1.04)], 30)]), fill=TWO, color="ink", width=1.1)
    c.polygon(loop([(0.10, Y), (0.24, Y + 0.23), (0.60, Y + 0.18), (0.96, Y + 0.25), (1.24, Y + 0.19), (1.38, Y), (1.24, Y - 0.19), (0.96, Y - 0.25), (0.60, Y - 0.18), (0.24, Y - 0.23)]), fill=ONE_PALE, color="ink", width=1.2)
    cells = {"E": (0.86, Y), "H1": (1.17, Y + 0.10), "H2": (1.17, Y - 0.10)}
    c.polygon(oval(*cells["E"], 0.13, 0.125), fill=ONE, color="ink", width=1.0)
    for k, m in (("H1", 1), ("H2", -1)):
        c.polygon(loop([(1.36, Y + 0.005 * m), (1.25, Y + 0.155 * m), (1.10, Y + 0.19 * m), (1.01, Y + 0.11 * m), (1.08, Y + 0.012 * m)]), fill=tint("series3", 0.35), color="ink", width=1.0)
    c.circle((0.44, Y + 0.05), 0.05, fill="white", color="series3", width=1.0)
    c.circle((0.44, Y - 0.055), 0.05, fill="white", color="series3", width=1.0)
    for k, (x, y) in cells.items():
        if k not in dead:
            c.label((x, y), rf"\mathrm{{{k[0]}}}", pos="center")
    for k in dead:
        cross(c, *cells[k], 0.10, 2.2)


@figure("p1-10-laser", size=(W, H), aspect="equal", panels=4, cols=2,
        alt="Four panels, each with the end of a naked embryo sac and a pollen tube coming from the right. Panel a, all cells alive: the tube bends to the sac and arrives. Panel "
            "b, the egg cell crossed out: the tube arrives. Panel c, one helper crossed out: the tube arrives. Panel d, both helpers crossed out: the tube grows straight past.")
def laser(a, b, d, e):
    for c, dead, words in ((a, (), "all cells alive"), (b, ("E",), "without the egg cell"), (d, ("H1",), "without one helper"), (e, ("H1", "H2"), "without both helpers")):
        c.view(0, PW, 0, PH)
        sac(c, dead)
        if len(dead) < 2:
            tip_of([(PW, 1.16), (2.06, 1.10), (1.72, 0.90), (1.55, 0.66), (1.42, Y)], 0.11, "white", c, width=1.0)
        else:
            tip_of([(PW, 1.16), (2.10, 1.13), (1.60, 1.14), (1.02, 1.13)], 0.11, "white", c, width=1.0)
        c.caption = words
