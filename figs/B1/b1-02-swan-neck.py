"""B1, Chapter 2, fig:b1-02-swan-neck (section 2). The life of one flask with a bent neck in five panels, and a second flask that is tilted."""

import numpy as np

from _b1_02 import CLOUDY, CUT, SWAN, bend_dust, flame, flask, grains, line, neck_line, pool, say, w
from bhb.figlib import MAIN, figure
from bhb.figlib.bio import shape as sh

PANELS = 6
W, H = w(1), 3.60


@figure("b1-02-swan-neck", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Six panels with the same flask. a: the broth boils over a flame, bubbles rise and steam leaves the bent neck. b: the flask cools, air goes in, and "
            "dust grains lie in the lowest bend of the neck. c: months later the broth is still clear and the bend is full of dust. d: the neck is cut off, and "
            "dust falls straight into the broth. e: two days later the broth of the cut flask is cloudy. f: another flask is tilted so far that broth has run "
            "into the bend, and there and in the flask growth begins.")
def strip(a, b, d, e, f, g):
    for c in (a, b, d, e, f, g):
        c.view(-1.25, 2.95, -1.78, 2.10)
    # a: boiling
    flask(a, 0, 0, 1, broth="clear")
    flame(a, 0, -1.72, 0.62)
    for x, y, r in ((-0.35, -0.55, 0.07), (0.1, -0.7, 0.05), (0.32, -0.45, 0.08), (-0.1, -0.38, 0.06), (-0.55, -0.36, 0.05), (0.55, -0.62, 0.05)):
        a.circle((x, y), r, fill="white", color="accent", width=0.7)
    for k in (0, 1, 2):
        x = 2.08 + 0.17 * k
        line(a, (x, 1.58), (x + 0.09, 1.70), (x - 0.02, 1.84), (x + 0.08, 2.0), color="muted", width=1.0)
    say(a, 2.02, 0.45, "steam")
    a.caption = "boil"
    # b: air goes in
    q = flask(b, 0, 0, 1)
    grains(b, q(bend_dust(5, 3, 0.10)), 0.10)
    grains(b, [(2.45, 1.72), (2.30, 1.95), (2.62, 1.98)], 0.10, seed=5)
    b.arrow((2.72, 1.90), (2.26, 1.50), color="ink", width=1.2)
    say(b, 2.42, 0.62, "dust")
    b.path([(2.10, 0.70), (1.68, 0.90)], color="ink", width=0.6)
    b.caption = "cool: air goes in"
    # c: months later
    q = flask(d, 0, 0, 1)
    grains(d, q(np.vstack([bend_dust(15, 4, 0.17), bend_dust(9, 5, 0.09) + (0, 0.04)])), 0.10)
    d.caption = "months later"
    # d: cut
    flask(e, 0, 0, 1, neck=CUT, jag=True)
    ln = neck_line(SWAN)[42:]
    nr = sh.normals(ln)
    for m in (1, -1):
        e.path(ln + m * nr * 0.075 + (0.32, -1.25), color="muted", width=0.9)
    grains(e, [(0.02, 1.86), (-0.22, 2.0), (0.24, 1.98), (0.0, 1.30), (0.05, 0.85), (-0.12, 0.45), (0.14, 0.12), (-0.02, -0.12)], 0.10, seed=7)
    e.arrow((0.55, 1.95), (0.55, 1.45), color="ink", width=1.2)
    e.caption = "neck cut off: dust falls in"
    # e: cloudy
    flask(f, 0, 0, 1, neck=CUT, jag=True, broth="cloudy")
    f.caption = "two days later"
    # f: tilted
    q = flask(g, 0, 0, 1, angle=-24, level=-0.10, broth="cloudy", seed=3)
    p = pool(q, 0.26)
    g.polygon(p, fill=CLOUDY, color=None)
    rs = sh.rng("pool")
    m = rs.uniform(p.min(axis=0), p.max(axis=0), (900, 2))
    m = m[sh.inside(p, m)][:45]
    g.stipple(m, 0.05, color="accent", layer=MAIN)
    grains(g, q(bend_dust(7, 6, 0.10)), 0.09)
    g.caption = "tilted: broth meets dust"
