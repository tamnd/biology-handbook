"""F5, Chapter 14, fig:f5-14-interval (05-how-sure-of-a-fitted-number.md). One rule twice: a hill of the likelihood with
a level 1.92 below its top, and a valley of the misfit with a level above its bottom."""

import math

from _f5_14 import CODE, SIGMA2, axes, best_top, fit, sheet, tubes, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.45)


def drop(mu, n=400, total=1872):
    return -n * (mu - total / n) + total * math.log(mu * n / total)


def crossing(f, level, a, b):
    """The place between a and b where f takes the level; f - level changes its sign once."""
    up = f(b) > level
    for _ in range(60):
        m = (a + b) / 2
        a, b = (a, m) if (f(m) > level) == up else (m, b)
    return (a + b) / 2


@figure("f5-14-interval", size=SIZE,
        alt="Panel a: a hill with its top at 4.68 and a dashed level 1.92 below it, with dotted lines down to 4.47 and"
            " 4.90. Panel b: a valley with its lowest point at 17.9 and a dashed level at 3.99, with dotted lines down"
            " to 16.0 and 19.9.")
def interval(c):
    sheet(c, *SIZE)
    s, v = tubes()
    words(c, 0.0, 2.2, "(a)", pos="right")
    words(c, 2.72, 2.2, "(b)", pos="right")
    lo, hi = crossing(drop, -1.92, 4.2, 4.68), crossing(drop, -1.92, 4.68, 5.2)
    f = axes(c, (4.2, 5.2), (-6, 0.5), (0.45, 0.48, 2.35, 1.8), [(4.2, "4.2"), (lo, "4.47"), (hi, "4.90"), (5.2, "5.2")],
             [(q, str(q) if q == 0 else f"$-{-q}$") for q in (0, -2, -4, -6)], "cells in a square", "change of $\\ln L$",
             drop=0.33)
    c.segment(f(4.2, -1.92), f(5.2, -1.92), color="ink", width=0.7, dash="dashed")
    c.path([f(4.2 + i / 100, drop(4.2 + i / 100)) for i in range(101) if drop(4.2 + i / 100) > -6], color="accent",
           width=1.3)
    for x in (lo, hi):
        c.path([f(x, -6), f(x, -1.92)], color="muted", width=0.8, dash="dotted")
        c.point(f(x, -1.92), r=1.6)
    c.point(f(4.68, 0), r=2.0)
    top, half = fit(s, v)
    low = best_top(s, v, half)[1]
    level = low + 3.84 * SIGMA2

    def m(k):
        return best_top(s, v, k)[1]

    lo, hi = crossing(m, level, 14, half), crossing(m, level, half, 22)
    assert round(lo, 1) == 16.0 and round(hi, 1) == 19.9
    g = axes(c, (14, 22), (0, 12), (3.15, 0.48, 5.0, 1.8), [(14, "14"), (lo, "16.0"), (hi, "19.9"), (22, "22")],
             [(q, str(q)) for q in (0, 4, 8, 12)], "half point (mmol/L)", "misfit", drop=0.33)
    c.segment(g(14, level), g(22, level), color="ink", width=0.7, dash="dashed")
    c.path([g(14 + 8 * i / 100, m(14 + 8 * i / 100)) for i in range(101) if m(14 + 8 * i / 100) < 12], color="accent",
           width=1.3)
    for x in (lo, hi):
        c.path([g(x, 0), g(x, level)], color="muted", width=0.8, dash="dotted")
        c.point(g(x, level), r=1.6)
    c.point(g(half, low), r=2.0)
