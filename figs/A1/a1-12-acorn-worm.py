"""A1, Chapter 12, fig:a1-12-acorn-worm (section 6). A whole acorn worm, and its front end cut along the middle with four gill slits."""

import numpy as np

from _a1_12 import CODE, acorn_worm, lead, say, w  # noqa: F401
from _layers import INNER, MIDDLE, OUTER, dots, legend
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6


def band(c, pts, fill, wide, width=0.6):
    c.polygon(sh.tube(sh.spline(np.array(pts, float), n=8), np.full((len(pts) - 1) * 8 + 1, wide)), fill=fill, color="ink", width=width)


@figure("a1-12-acorn-worm", size=(W, H), aspect="equal",
        alt="Above, a whole acorn worm from the side with proboscis, collar, trunk and a row of small slits. Below, its front end cut along the middle in layer colours: the mouth"
            " lies under the proboscis, four slits lead from the throat to the back, arrows show water leaving through them and food going on along the gut.")
def worm(c):
    c.view(0, W, 0, H)
    acorn_worm(c, 2.62, 3.0, 3.9, fill=tint("series2", 0.6), wave=0.02)
    say(c, 1.27, 3.47, "proboscis")
    say(c, 1.86, 3.47, "collar")
    say(c, 2.5, 3.47, "gill slits")
    lead(c, (2.4, 3.38), (2.2, 3.12))
    say(c, 3.75, 3.35, "trunk")
    # the cut
    y0 = 1.45
    # proboscis
    tip = np.array([(0.35, 1.5), (0.5, 1.82), (0.95, 1.99), (1.4, 1.86), (1.62, 1.62), (1.55, 1.42), (1.25, 1.18), (0.85, 1.06), (0.5, 1.18)])
    out = sh.spline(tip, n=8, closed=True)
    c.polygon(out, fill=OUTER, color="ink", width=0.7)
    flesh = sh.offset(out if sh.area(out) > 0 else out[::-1], -0.055)
    c.polygon(flesh, fill=MIDDLE, color="ink", width=0.4)
    c.stipple(dots(flesh, step=0.085), 0.02, color="series2", layer=2)
    # back wall: collar, then pieces between the slits
    top = 1.93
    cuts = [2.36, 2.72, 3.08, 3.44]
    gap = 0.12
    edges = [1.56] + [v for x in cuts for v in (x - gap / 2, x + gap / 2)] + [5.02]
    for a, b in zip(edges[::2], edges[1::2], strict=True):
        hi = top + (0.13 if a < 2 else 0.0)
        box = lambda u0, u1, v0, v1: np.array([(u0, v0), (u1, v0), (u1, v1), (u0, v1)])  # noqa: E731
        c.polygon(box(a, b, 1.70, hi), fill=OUTER, color="ink", width=0.7)
        c.polygon(box(a + 0.045, b - 0.045 if b < 5 else b, 1.76, hi - 0.055), fill=MIDDLE, color="ink", width=0.4)
        if b - a < 0.3:
            c.stipple([((a + b) / 2 - 0.045, 1.81), ((a + b) / 2 + 0.04, 1.84)], 0.02, color="series2", layer=2)
        else:
            c.stipple(dots(box(a + 0.045, b - 0.045, 1.76, hi - 0.055), step=0.085, seed=str(a)), 0.02, color="series2", layer=2)
        c.polygon(box(a, b, 1.70, 1.765), fill=INNER, color="ink", width=0.5)
        for u in np.arange(a + 0.07, b - 0.03, 0.075):
            c.segment((u, 1.70), (u, 1.765), color="series3", width=0.5)
    # belly wall with the lower lip of the collar
    for x0, x1, v0, v1 in ((1.62, 2.14, 0.86, 1.2), (2.14, 5.02, 0.96, 1.2)):
        c.polygon(np.array([(x0, v0), (x1, v0), (x1, v1), (x0, v1)]), fill=OUTER, color="ink", width=0.7)
        q = np.array([(x0 + 0.05, v0 + 0.055), (x1, v0 + 0.055), (x1, v1 - 0.06), (x0 + 0.05, v1 - 0.06)])
        c.polygon(q, fill=MIDDLE, color="ink", width=0.4)
        c.stipple(dots(q, step=0.085, seed=str(x0)), 0.02, color="series2", layer=2)
        c.polygon(np.array([(x0, v1 - 0.065), (x1, v1 - 0.065), (x1, v1), (x0, v1)]), fill=INNER, color="ink", width=0.5)
        for u in np.arange(x0 + 0.07, x1 - 0.03, 0.075):
            c.segment((u, v1 - 0.065), (u, v1), color="series3", width=0.5)
    # flows
    c.spline([(0.75, 0.74), (1.15, 0.92), (1.46, 1.28), (1.95, 1.45)], color="ink", width=1.5, arrow="->")
    for x in cuts:
        c.path([(x, 1.5), (x, 2.16)], color="ink", width=1.3, arrow="->")
    c.path([(3.75, y0), (4.75, y0)], color="ink", width=1.5, arrow="->")
    say(c, 0.6, 0.62, "water and food")
    say(c, 2.9, 2.29, "water out")
    say(c, 2.75, 1.36, "throat")
    say(c, 4.25, 1.32, "food goes on")
    say(c, 1.62, 0.62, "mouth")
    lead(c, (1.6, 0.71), (1.585, 1.16))
    say(c, 0.02, 2.42, "\\textit{front end, cut along the middle}", pos="right")
    legend(c, 0.9, 0.14, [("outer", "outer layer", 1.3), ("middle", "middle layer", 1.4), ("inner", "inner layer")])
