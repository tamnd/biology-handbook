"""B1, Chapter 2, fig:b1-02-one-kind (section 3). From a mixture to one kind in four steps."""

import numpy as np

from _b1_02 import FAINT, colonies, dish, heap, rod, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 1.72


def three(c, p, k, r):
    """A colony of the kind 0, 1 or 2: filled, white or black."""
    c.circle(p, r, fill=("accent", "white", "ink")[k], color="ink", width=0.6)


@figure("b1-02-one-kind", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels. a: a fine wire draws a zigzag line over a round plate of jelly, and dots of three kinds, red, white and black, lie ever further apart "
            "along the line. b: enlarged, one single rod lies on the jelly, far from the next. c: the rod has become a heap of many rods. d: a clean plate where "
            "one colony has been spread, and all colonies are alike.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-0.64, 0.64, -0.66, 0.66)
    zig = [(-0.36, 0.42), (0.36, 0.40), (-0.46, 0.24), (0.47, 0.18), (-0.50, 0.04), (0.50, -0.08), (-0.46, -0.20), (0.38, -0.36), (-0.24, -0.42)]
    for c, seed in ((a, 1), (e, 2)):
        dish(c, 0, 0, 0.62)
        c.path(zig, color="muted", width=0.7)
        ln = sh.resample(zig, n=1200)
        s = sh.steps(ln)
        rs = sh.rng("streak", seed)
        x, k = 0.02, 0
        gaps = np.concatenate([np.full(34, 0.052), np.linspace(0.06, 0.40, 14), np.full(20, 0.50)])
        for g in gaps:
            if x > s[-1]:
                break
            p = ln[int(np.searchsorted(s, x))]
            three(c, p, int(rs.randint(0, 3)) if c is a else 0, 0.026 if g < 0.06 else 0.036)
            x += g
            k += 1
    a.path([(-0.24, -0.42), (0.62, -0.60)], color="ink", width=1.6)
    a.circle((-0.275, -0.413), 0.036, color="ink", width=1.3)
    a.caption = "thin out"
    for c in (b, d):
        c.circle((0, 0), 0.62, fill=FAINT, color="ink", width=1.0)
    rod(b, 0.02, 0.02, 0.21, 0.075, 25)
    b.caption = "one cell stays"
    for m, t in heap(34, 0.40, 0.17, 0.062, 5):
        rod(d, *m, 0.17, 0.062, t)
    d.caption = "a heap in place"
    e.caption = "do it again"
