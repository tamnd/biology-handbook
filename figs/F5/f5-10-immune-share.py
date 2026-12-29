"""F5, Chapter 10, fig:f5-10-immune-share (06-vaccination-in-the-model.md). The immune share at the threshold, and what a smaller
share does."""

import numpy as np

from _f5_10 import CODE, Plot, final, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.75


@figure("f5-10-immune-share", size=(W, H), aspect="equal",
        alt="Panel a: immune share at the threshold against R nought from 1 to 20. The curve starts at 0, passes 0.50 at 2,"
            " 0.80 at 5, 0.92 at 12 and 0.94 at 18. A band from 12 to 18 is named measles, value often cited. Panel b:"
            " share of all people infected against the share immune at the start, for R nought 2. The solid curve falls"
            " from 0.80 at 0 to 0.36 at 0.3 and to 0 at 0.5. A dashed straight line, only the immune are spared, falls"
            " from 0.80 to 0 at 1. The gap between the lines is named protected by others.")
def immune_share(c):
    c.view(0, W, 0, H)
    c.text((0.02, 2.64), "\\strut (a)~immune share needed", pos="right")
    f = Plot(c, (0, 20), (0, 1), (0.4, 0.5, 2.3, 2.25))
    c.polygon([f(12, 0), f(18, 0), f(18, 1), f(12, 1)], fill=tint("accent", 0.88), color=None)
    f.axes((1, 5, 10, 15, 20), (0, 0.5, 1), "$R_0$")
    r = np.concatenate([np.linspace(1, 3, 30), np.linspace(3.2, 20, 40)])
    f.line(r, 1 - 1 / r, color="accent", width=1.7)
    lines(c, f(15, 0)[0], f(0, 0.66)[1], ["measles,", "value", "often", "cited"])
    c.text((2.68, 2.64), "\\strut (b)~share infected in the end", pos="right")
    g = Plot(c, (0, 1), (0, 0.85), (3.05, 0.5, 5.05, 2.25))
    v = np.linspace(0, 1, 101)
    z = np.array([(1 - q) * final(2 * (1 - q)) for q in v])
    line = final(2) * (1 - v)
    c.polygon([g(a, b) for a, b in zip(v, line, strict=True)] + [g(a, b) for a, b in zip(v[::-1], z[::-1], strict=True)], fill=tint("accent", 0.88), color=None)
    g.axes((0, 0.5, 1), (0, 0.2, 0.4, 0.6, 0.8), "share immune at the start")
    g.line(v, line, color="ink", width=1.1, dash="dashed")
    g.line(v, z, color="accent", width=1.7)
    lines(c, g(0.62, 0)[0], g(0, 0.78)[1], ["only the immune", "are spared"])
    lines(c, g(0.86, 0)[0], g(0, 0.47)[1], ["protected", "by others"])
    c.arrow(g(0.78, 0.33), g(0.6, 0.18), width=0.8)
