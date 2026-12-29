"""M1, Chapter 14, fig:m1-14-three-patterns. Where a blocker sits and what it does to the curve of rate against substrate,
in three models; the blocker is at twice its inhibition constant in each."""

import numpy as np
from _m1_14 import INH, SUB, Graph, body, inch, lines, plug, wedge
from bhb.figlib import figure

CURVES = (("competitive", lambda s: s / (3 + s)), ("uncompetitive", lambda s: s / (1 + 3 * s)),
          ("non-competitive", lambda s: s / (3 * (1 + s))))


def icon(c, k, x, y):
    if k == 0:
        body(c, x, y, 0.62)
        plug(c, x, y, 0.62, color=INH, k=0.45)
    elif k == 1:
        body(c, x, y, 0.62, extra=True)
        plug(c, x, y, 0.62)
        wedge(c, x, y, 0.62)
    else:
        for d, full in ((-0.40, False), (0.34, True)):
            body(c, x + d, y, 0.62, extra=True)
            wedge(c, x + d, y, 0.62)
            if full:
                plug(c, x + d, y, 0.62)


@figure("m1-14-three-patterns", size=(5.29, 2.75),
        alt="Three panels, each with a small enzyme above and a graph below. In each graph a blue curve shows the rate with"
            " no blocker and an orange dashed curve the rate with a blocker. Panel a, competitive: the blocker fills the"
            " active site; the dashed curve starts much lower and comes near to the blue one at high substrate. Panel b,"
            " uncompetitive: the blocker sits at the side of an enzyme whose active site holds substrate; the curves are"
            " close together at low substrate and far apart at high substrate. Panel c, non-competitive: the blocker sits"
            " at the side with or without substrate; the dashed curve is one third of the blue one everywhere.")
def draw(c):
    inch(c)
    s = np.linspace(0, 10, 140)
    for k, (name, f) in enumerate(CURVES):
        x = 0.32 + 1.74 * k
        g = Graph(c, 1.36, 1.15, (0, 10), (0, 1), (0, 5, 10), (0, 0.5, 1) if k == 0 else (), at=(x, 0.25))
        if k:
            for v in (0.5, 1.0):
                c.path([g(0, v), g(10, v)], color="light", width=0.5)
        c.path([g(v, v / (1 + v)) for v in s], color=SUB, width=1.6)
        c.path([g(v, f(v)) for v in s], color=INH, width=1.6, dash="dashed")
        icon(c, k, x + 0.68, 1.86)
        lines(c, (x + 0.68, -0.34), f"({'abc'[k]}) {name}", pos="center")
    c.text((2.74, 0.02), r"substrate, in units of $K_\mathrm{M}$", pos="below", size="small", gap=0)
    c.text((0.02, 1.50), r"$v/V_\mathrm{max}$", pos="above right", size="small", gap=0)
