"""C1, Chapter 13, fig:lab-mitotic-index. The lab result: the mitotic index of five onion root tips, its mean with
the standard error, and a low control from higher up the root. The cycle time follows from T = t_M / f. The numbers
are the simulated indices of the chapter table, so the caption is marked simulated. A plot of our own, aspect auto."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure, physics as ph, tint
from _c1_13 import FOLLOW


CODE = "C1"

INDEX = (0.110, 0.090, 0.119, 0.095, 0.116)
MEAN, SE = 0.106, 0.006
CONTROL = 0.011
T_M = 2.0                       # the length of mitosis, in hours
assert abs(np.mean(INDEX) - MEAN) < 5e-4
assert abs(T_M / MEAN - 18.9) < 0.3     # T = t_M / f gives about 19 h


@figure("c1-13-lab-mitotic-index", size=(4.28, 2.4), alt="Left, a bar chart of the mitotic index of five onion root tips, each between about 0.09 and 0.12, with a "
            "dashed line at the mean of 0.106 carrying a small error bar for its standard error. A single low bar at "
            "about 0.01, set apart and labelled control, comes from higher up the root. Right, the formula T equals t "
            "sub M over f, with t sub M of 2 hours and f of 0.106, giving T of about 19 hours.")
def lab_mitotic_index(c):
    f = plot_in(c, 4.28, 2.4, (0, 7.0), (0, 0.15), y="mitotic index", left=0.42, foot=0.42, right=1.2, xticks=[],
                yticks=[0, 0.05, 0.1, 0.15])
    for x, v in [(0.8 + 0.85 * i, v) for i, v in enumerate(INDEX)] + [(6.2, CONTROL)]:
        c.polygon([f(x - 0.3, 0), f(x + 0.3, 0), f(x + 0.3, v), f(x - 0.3, v)], fill=tint("muted", 0.6), color="muted", width=1.0)
    y = f(0, 0)[1]
    c.text((f(2.5, 0)[0], y), "five tips", pos="below", gap=4)
    c.text((f(6.2, 0)[0], y), "control", pos="below", gap=4)
    c.segment(f(0.3, MEAN), f(5.2, MEAN), color=FOLLOW, width=1.2, dash="dashed")
    f.errorbars([5.2], [MEAN], yerr=[SE], color=FOLLOW)
    c.text(f(5.45, 0.13), "mean 0.106", pos="center", color=FOLLOW)
    c.label((3.3, 1.75), r"T = \dfrac{t_M}{f}", pos="right", color="ink")
    c.label((3.3, 1.25), r"t_M = 2\ \mathrm{h}", pos="right", color="ink")
    c.label((3.3, 0.95), r"f = 0.106", pos="right", color="ink")
    c.label((3.3, 0.6), r"T \approx 19\ \mathrm{h}", pos="right", color=FOLLOW)
