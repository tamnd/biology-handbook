"""A1, Chapter 4, fig:a1-04-comb-jelly (03-comb-jellies.md). The plan of a comb jelly in the layer colours of the volume, and a
sticky cell with prey."""

import numpy as np

from _a1_04 import CODE, INNER, OUTER, at, comb_rows, egg, ellipse, tentacle, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

H, WA, WB = 3.15, 3.55, 1.55
X, Y, S = 1.66, 1.75, 2.0


def gut(c):
    """The throat and the stomach: the inner layer as a double edge round the white cavity, with two canals to the rows."""
    for side in (1, -1):
        c.path(at(sh.spline(np.array([(0.02 * side, 0.02), (0.16 * side, 0.08), (0.31 * side, 0.07)]), n=6), X, Y, S),
               color=tint("series3", 0.25), width=2.2)
    shape = [(-0.035, -0.5), (-0.05, -0.3), (-0.045, -0.15), (-0.1, -0.03), (-0.09, 0.1), (0, 0.15), (0.09, 0.1), (0.1, -0.03),
             (0.045, -0.15), (0.05, -0.3), (0.035, -0.5)]
    p = sh.spline(np.array(shape), n=8)
    c.polygon(at(sh.tube(p, 0.055), X, Y, S), fill=INNER, color="ink", width=0.5)
    c.polygon(at(p, X, Y, S), fill=INNER, color=None)
    q = sh.spline(np.array(shape) * (0.55, 1) + (0, -0.008), n=8)
    c.polygon(at(q, X, Y, S), fill="white", color="ink", width=0.5)


def leader(c, p, q):
    c.segment(p, q, color="muted", width=0.6)


@figure("a1-04-comb-jelly", size=(w(1), 3.5), panels=2, ratios=(WA, WB),
        alt="Panel a: an egg-shaped body from the side with the mouth below and the organ of balance on top, five rows of comb"
            " plates in view, a throat and a stomach, and two tentacles with side threads. Panel b: a sticky cell with a round"
            " head full of drops of glue on a coiled thread, with prey stuck to it.")
def comb_jelly(a, b):
    a.view(0, WA, 0, H)
    a.polygon(at(egg(0.022), X, Y, S), fill=OUTER, color="ink", width=0.8)
    a.polygon(at(egg(-0.012), X, Y, S), fill=tint("light", 0.6), color="ink", width=0.5)
    gut(a)
    tentacle(a, X, Y, S, [(-0.3, 0.05), (-0.42, 0.02), (-0.5, -0.2), (-0.46, -0.5), (-0.53, -0.72)], side=-1)
    tentacle(a, X, Y, S, [(0.3, 0.05), (0.42, 0.02), (0.5, -0.2), (0.46, -0.5), (0.53, -0.72)], side=1)
    for side in (1, -1):                                                   # the sheath from which a tentacle comes
        a.circle(at([(0.3 * side, 0.05)], X, Y, S)[0], 0.05, color="ink", width=0.6, fill="white", n=20)
    comb_rows(a, X, Y, S, spine=True)
    a.polygon(at(ellipse(0.045, 0.03, y=0.525), X, Y, S), fill="white", color="ink", width=0.7)
    a.circle((X, Y + 0.53 * S), 0.024, color="ink", width=0.5, fill="ink", n=12)
    a.text((X + 0.2, 2.98), "\\strut organ of balance", pos="right")
    leader(a, (X + 0.23, 2.96), (X + 0.1, 2.83))
    left = X - 1.0
    a.text((left, 2.42), "\\strut comb row", pos="left")
    leader(a, (left - 0.02, 2.42), at([(-0.24, 0.29)], X, Y, S)[0])
    a.text((X + 0.98, 2.42), "\\strut jelly", pos="right")
    leader(a, (X + 1.0, 2.42), at([(0.12, 0.33)], X, Y, S)[0])
    a.text((X + 1.13, 1.96), "\\strut inner layer", pos="right")
    leader(a, (X + 1.15, 1.96), at([(0.1, 0.045)], X, Y, S)[0])
    a.text((left - 0.13, 2.0), "\\strut outer layer", pos="left")
    leader(a, (left - 0.15, 1.97), at([(-0.425, 0.045)], X, Y, S)[0])
    a.text((X, 0.36), "\\strut mouth")
    leader(a, (X, 0.47), (X, 0.72))
    a.text((X + 1.13, 0.62), "\\strut tentacle", pos="right")
    leader(a, (X + 1.15, 0.64), (X + 0.985, 0.72))
    a.caption = "the body"
    b.view(0, WB, 0, H)
    x, y = 0.72, 1.72
    u = np.linspace(0, 1, 160)
    coil = np.stack([x + 0.13 * np.sin(2 * np.pi * 6 * u) * np.minimum(1, 6 * (1 - u) + 0.1), 0.62 + (y - 0.26 - 0.62) * u], axis=1)
    b.path([(x, 0.4), *coil], color="ink", width=1.0)
    b.segment((0.3, 0.4), (1.15, 0.4), color="ink", width=1.0)
    b.circle((x, y), 0.27, color="ink", width=0.9, fill=OUTER, n=48)
    for t in np.radians(np.arange(0, 360, 30)):
        b.circle((x + 0.25 * np.cos(t), y + 0.25 * np.sin(t)), 0.055, color="ink", width=0.6, fill="white", n=16)
    prey = at(sh.spline(np.array([(-0.32, 0), (-0.12, 0.13), (0.12, 0.12), (0.3, 0.02), (0.12, -0.1), (-0.12, -0.12)]), n=8, closed=True),
              x, y + 0.42, 1.0)
    b.polygon(prey, fill=tint("muted", 0.6), color="ink", width=0.8)
    b.circle((x + 0.2, y + 0.45), 0.022, color=None, fill="ink", n=10)
    for d in (-0.12, 0.0, 0.12):
        b.path([(x + d, y + 0.53), (x + d - 0.05, y + 0.64)], color="ink", width=0.7)
    b.path(sh.spline(np.array([(x + 0.28, y + 0.44), (x + 0.42, y + 0.56), (x + 0.55, y + 0.5)]), n=6), color="ink", width=0.7)
    b.text((x, 2.58), "\\strut prey")
    b.text((x + 0.31, y - 0.07), "\\strut glue", pos="right")
    b.text((x + 0.2, 0.95), "\\strut thread", pos="right")
    b.caption = "a sticky cell"
