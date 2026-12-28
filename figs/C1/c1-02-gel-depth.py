"""C1, Chapter 2, fig:gel-depth. The dye depth bends with time; its square is a straight line. Simulated data."""

import numpy as np

from bhb.figlib import FULL, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY  # noqa: F401

# (time in hours, the five depths in millimetres) from simlab.py (seed 20270102), beside this program
RUNS = [(1, [1.0, 1.5, 1.5, 1.5, 1.0]), (4, [3.0, 2.5, 3.0, 2.5, 3.0]), (9, [4.0, 4.0, 4.5, 4.5, 4.0])]
SE = 0.12


@figure("c1-02-gel-depth", size=(4.2, 2.1), panels=2, aspect="auto",
        alt="Two panels with simulated points and error bars. Left: depth against time, 1.3 millimetres at 1 "
            "hour, 2.8 at 4 hours and 4.2 at 9 hours, on a curve that bends over. Right: depth squared against "
            "time, with the points near a straight line through zero.")
def gel_depth(a, b):
    means = [np.mean(v) for _, v in RUNS]
    assert [round(m, 1) for m in means] == [1.3, 2.8, 4.2]
    assert [round(m ** 2, 1) for m in means] == [1.7, 7.8, 17.6]
    rng = np.random.default_rng(2)
    for c, top, ticks, y, unit in ((a, 5, [0, 1, 2, 3, 4, 5], r"\mathrm{depth}", r"\mathrm{mm}"),
                                   (b, 20, [0, 5, 10, 15, 20], r"\mathrm{depth}^2", r"\mathrm{mm}^2")):
        c.view(0, 2.0, 0, 1.98)
        f = ph.Frame(c, (0, 10), (0, top), box=(0.24, 0.42, 1.85, 1.55))
        f.axes(x="", y=y, yunit=unit, xticks=[0, 4, 8], yticks=ticks, grid=True, over=(0.12, 0.14))
        c.label((1.95, 0.0), r"\mathrm{time}\;(\mathrm{h})", pos="above left", gap=1)
        c.text(f(9.8, 0.07 * top), "simulated", pos="left", color="muted", size="footnotesize")
        if c is a:
            f.curve(lambda t: 1.4 * np.sqrt(t), 0.05, 10, color="muted", width=1.0, dash="dashed", label=None)
        else:
            f.curve(lambda t: 1.95 * t, 0, 10, color="muted", width=1.0, label=None)
        for (t, v), m in zip(RUNS, means):
            if c is a:
                for d in v:
                    a.point(f(t + rng.uniform(-0.25, 0.25), d), color="light", r=1.6)
                f.errorbars([t], [m], yerr=[SE], color=KEY)
            else:
                f.errorbars([t], [m ** 2], yerr=[2 * m * SE], color=KEY)
