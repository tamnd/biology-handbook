"""F5, Chapter 9, fig:f5-09-paramecium (section 7). Gause's counts of two kinds of Paramecium, separate and together,
with the fitted equations of competition."""

from _f5_09 import CODE, axes, sheet, solve, table, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.5)
R1, K1, R2, K2, ALPHA, BETA = 0.79, 543, 0.66, 202, 2.36, 0.39     # our fit by least squares, per day


def together(x, y):
    return R1 * x * (1 - (x + ALPHA * y) / K1), R2 * y * (1 - (y + BETA * x) / K2)


@figure("f5-09-paramecium", size=SIZE,
        alt="Two graphs of cells against days. P. aurelia climbs to about 530 in separate tubes and 340 in shared ones."
            " P. caudatum levels off near 200, and in shared tubes rises to 124 and falls to 20 to 40.")
def paramecium(c):
    sheet(c, *SIZE)
    rows = table("gause-paramecium", "paramecium.csv")
    both = solve(together, (2, 2), 25)
    for x0, name, kind, i, top, ticks in ((0.0, "(a)", "aurelia", 0, 620, (0, 200, 400, 600)),
                                          (2.7, "(b)", "caudatum", 1, 250, (0, 50, 100, 150, 200, 250))):
        words(c, x0, 2.26, name, pos="right")
        c.text((x0 + 0.3, 2.26), "\\strut \\textit{P. " + kind + "}", pos="right", gap=0)
        f = axes(c, (0, 25.5), (0, top), (x0 + 0.4, 0.45, x0 + 2.33, 1.75), [(t, str(t)) for t in range(0, 26, 5)],
                 [(t, str(t)) for t in ticks], "days", "cells in a sample")
        start = (2, 0) if i == 0 else (0, 2)
        own = solve(together, start, 25)
        c.path([f(0.01 * k, p[i]) for k, p in enumerate(own) if k % 25 == 0], color="ink", width=1.0)
        c.path([f(0.01 * k, p[i]) for k, p in enumerate(both) if k % 25 == 0], color="accent", width=1.0, dash="dashed")
        for r in rows:
            if r["species"] == kind:
                p = f(int(r["day"]), float(r["individuals"]))
                alone = r["culture"] == "separate"
                c.circle(p, 0.029, fill="ink" if alone else "white", color="ink" if alone else "accent", width=0.9)
        if i == 0:
            words(c, *f(8, 575), "separate", pos="left")
            words(c, *f(15, 250), "together", pos="right", color="accent")
        else:
            words(c, *f(8.6, 232), "separate", pos="left")
            words(c, *f(14.4, 112), "together", pos="right", color="accent")
