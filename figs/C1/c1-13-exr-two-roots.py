"""C1, Chapter 13, fig:exr-two-roots. For the exercise: two root types, each measured five times. Group A scatters
around a mitotic index of 0.10, group B around 0.04, and the two means do not overlap, so A has the shorter cycle.
The numbers are made up for the problem. A plot of our own, aspect auto."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure, physics as ph
from _c1_13 import FOLLOW


CODE = "C1"

A = (0.09, 0.11, 0.10, 0.12, 0.08)
B = (0.030, 0.050, 0.040, 0.045, 0.035)
assert abs(np.mean(A) - 0.10) < 1e-9
assert abs(np.mean(B) - 0.04) < 1e-9


@figure("c1-13-exr-two-roots", size=(3.47, 2.3), alt="A chart with two groups of five points. Group A, on the left, scatters around a mitotic index of 0.10; "
            "group B, on the right, scatters around 0.04. A rust-red bar marks the mean of each group with a small "
            "error bar. The two means do not overlap.")
def exr_two_roots(c):
    f = plot_in(c, 3.47, 2.3, (0, 3), (0, 0.15), y="mitotic index", left=0.42, foot=0.32, xticks=[],
                yticks=[0, 0.05, 0.1, 0.15])
    for x, name, vals in ((0.8, "A", A), (2.1, "B", B)):
        m = float(np.mean(vals))
        se = float(np.std(vals, ddof=1) / np.sqrt(len(vals)))
        for k, v in enumerate(vals):
            c.circle(f(x + (-0.24, 0.12, -0.08, 0.24, 0.02)[k], v), 0.035, fill="ink", color=None)
        c.segment(f(x - 0.4, m), f(x + 0.55, m), color=FOLLOW, width=1.4)
        f.errorbars([x + 0.55], [m], yerr=[se], color=FOLLOW)
        c.text((f(x, 0)[0], f(x, 0)[1]), name, pos="below", gap=4)
