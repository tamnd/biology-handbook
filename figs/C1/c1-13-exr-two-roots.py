"""C1, Chapter 13, fig:exr-two-roots. For the exercise: two root types, each measured five times. Group A scatters
around a mitotic index of 0.10, group B around 0.04, and the two means do not overlap, so A has the shorter cycle.
The numbers are made up for the problem. A plot of our own, aspect auto."""

import numpy as np

from bhb.figlib import figure, physics as ph

from _c1_13 import FOLLOW

CODE = "C1"

A = (0.09, 0.11, 0.10, 0.12, 0.08)
B = (0.030, 0.050, 0.040, 0.045, 0.035)
assert abs(np.mean(A) - 0.10) < 1e-9
assert abs(np.mean(B) - 0.04) < 1e-9


def _se(v):
    return float(np.std(v, ddof=1) / np.sqrt(len(v)))


@figure("c1-13-exr-two-roots", size=(3.45, 2.6), aspect="auto",
        alt="A chart with two groups of five points. Group A, on the left, scatters around a mitotic index of 0.10; "
            "group B, on the right, scatters around 0.04. A rust-red bar marks the mean of each group with a small "
            "error bar. The two means do not overlap.")
def exr_two_roots(c):
    f = ph.Frame(c, (0, 3), (0, 0.14), box=(0, 0, 3.4, 2.6))
    f.axes("", r"\text{mitotic index}", "", "", xticks=[], yticks=[0, 0.05, 0.10], over=(0.25, 0.2))

    rng = np.random.default_rng(7)
    for cx, vals, name in ((1.0, A, "A"), (2.0, B, "B")):
        jit = rng.uniform(-0.22, 0.22, size=len(vals))
        for dx, v in zip(jit, vals):
            c.point(f(cx + dx, v), color="muted", r=1.8)
        m, se = float(np.mean(vals)), _se(vals)
        l, r = f(cx - 0.3, m), f(cx + 0.3, m)
        c.segment((l[0], l[1]), (r[0], r[1]), color=FOLLOW, width=1.4)
        f.errorbars([cx + 0.3], [m], yerr=[se], color=FOLLOW)
        base = f(cx, 0)
        c.text((base[0], base[1] - 0.1), name, pos="below", color="ink", size="footnotesize")
