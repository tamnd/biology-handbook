"""F5, Chapter 5, fig:f5-05-stability-gallery. Four ways to be near a fixed point: node, spiral, saddle, and out."""

import math

from _f5_05 import CODE, flow, rest, run, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four small phase planes with a circle in the middle. Panel a: paths from all sides bend and run straight into a"
       " filled circle. Panel b: two paths wind round a filled circle and come closer with each turn. Panel c: arrows run"
       " to an open circle along one slanted line and away from it along another, and other paths come near and turn"
       " away. Panel d: paths wind outwards from an open circle.")
S = 0.52                   # inches from the middle to the edge of a panel


def linear(a, b, c, d):
    return lambda x, y: (a * x + b * y, c * x + d * y)


def at(q):
    return S * q[0], S * q[1]


@figure("f5-05-stability-gallery", size=(w(1), 1.5), panels=4, cols=4, alt=ALT)
def gallery(*cs):
    for c, words in zip(cs, ("stable node", "stable spiral", "saddle", "unstable spiral")):
        c.view(-0.62, 0.62, -0.62, 0.62)
        c.rounded_rect(-0.6, -0.6, 0.6, 0.6, 0.03, color="muted", width=0.5)
        c.caption = words
    f = linear(-1, 0.5, 0.5, -1)
    for s in ((-1, -0.35), (-0.35, -1), (1, 0.35), (0.35, 1), (-0.75, 0.95), (0.75, -0.95)):
        flow(cs[0], [at(q) for q in run(f, s, 9)[::5]], (0.45,), width=1.1)
    rest(cs[0], (0, 0))
    f = linear(-0.4, -2, 2, -0.4)
    for s in ((1, 0), (-1, 0)):
        flow(cs[1], [at(q) for q in run(f, s, 9)[::4]], (0.16, 0.5), width=1.1)
    rest(cs[1], (0, 0))
    f = linear(0, 1, 1, 0)
    c = cs[2]
    for k in (-1, 1):
        flow(c, [(-0.55 * k, 0.55 * k), (0, 0)], (0.55,), width=1.4)
        flow(c, [(0, 0), (0.55 * k, 0.55 * k)], (0.65,), width=1.4)
        for s in ((-1.05 * k, 0.75 * k), (-0.75 * k, 1.05 * k)):
            z = [q for q in run(f, s, 4) if max(abs(q[0]), abs(q[1])) <= 1.06]
            flow(c, [at(q) for q in z[::4]], (0.25, 0.85), width=1.0)
    rest(c, (0, 0), stable=False)
    f = linear(0.4, -2, 2, 0.4)
    for s in ((0.09, 0), (-0.09, 0)):
        z = [q for q in run(f, s, 9) if math.hypot(*q) <= 1.06]
        flow(cs[3], [at(q) for q in z[::4]], (0.5, 0.9), width=1.1)
    rest(cs[3], (0, 0), stable=False)
