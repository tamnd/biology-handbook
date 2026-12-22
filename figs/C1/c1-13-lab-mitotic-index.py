"""C1, Chapter 13, fig:lab-mitotic-index. The lab result: the mitotic index of five onion root tips, its mean with
the standard error, and a low control from higher up the root. The cycle time follows from T = t_M / f. The numbers
are the simulated indices of the chapter table, so the caption is marked simulated. A plot of our own, aspect auto."""

import numpy as np

from bhb.figlib import figure, physics as ph, tint

from _c1_13 import FOLLOW

CODE = "C1"

INDEX = (0.110, 0.090, 0.119, 0.095, 0.116)
MEAN, SE = 0.106, 0.006
CONTROL = 0.011
T_M = 2.0                       # the length of mitosis, in hours
assert abs(np.mean(INDEX) - MEAN) < 5e-4
assert abs(T_M / MEAN - 18.9) < 0.3     # T = t_M / f gives about 19 h


@figure("c1-13-lab-mitotic-index", size=(4.25, 2.4), aspect="auto",
        alt="Left, a bar chart of the mitotic index of five onion root tips, each between about 0.09 and 0.12, with a "
            "dashed line at the mean of 0.106 carrying a small error bar for its standard error. A single low bar at "
            "about 0.01, set apart and labelled control, comes from higher up the root. Right, the formula T equals t "
            "sub M over f, with t sub M of 2 hours and f of 0.106, giving T of about 19 hours.")
def lab_mitotic_index(c):
    f = ph.Frame(c, (0, 7.4), (0, 0.14), box=(0, 0, 4.4, 2.6))
    f.axes("", r"\text{mitotic index}", "", "", xticks=[], yticks=[0, 0.05, 0.10], over=(0.3, 0.2))

    bw = 0.5
    for i, v in enumerate(INDEX):
        cx = 0.8 + i * 0.72
        p0, p1 = f(cx - bw / 2, 0), f(cx + bw / 2, v)
        c.path([(p0[0], p0[1]), (p1[0], p0[1]), (p1[0], p1[1]), (p0[0], p1[1])],
               color="muted", width=1.0, closed=True, fill=tint("muted", 0.55))
    c.text((f(2.6, 0)[0], f(2.6, 0)[1] - 0.1), "five tips", pos="below", color="muted", size="footnotesize")

    # the control bar, set apart
    cx = 5.1
    p0, p1 = f(cx - bw / 2, 0), f(cx + bw / 2, CONTROL)
    c.path([(p0[0], p0[1]), (p1[0], p0[1]), (p1[0], p1[1]), (p0[0], p1[1])],
           color="muted", width=1.0, closed=True, fill=tint("muted", 0.55))
    c.text((f(cx, 0)[0], f(cx, 0)[1] - 0.1), "control", pos="below", color="muted", size="footnotesize")

    # the mean and its standard error, in the accent
    ml, mr = f(0.4, MEAN), f(4.5, MEAN)
    c.segment((ml[0], ml[1]), (mr[0], mr[1]), color=FOLLOW, width=1.2, dash="dashed")
    f.errorbars([4.5], [MEAN], yerr=[SE], color=FOLLOW)
    c.text((mr[0] + 0.05, mr[1]), "mean 0.106", pos="right", color=FOLLOW, size="footnotesize")

    # the formula, on the right (drawing units: the chart box ends at x = 4.4, y = 2.6)
    c.label((5.0, 2.15), r"T = \dfrac{t_M}{f}", pos="right", color="ink")
    c.label((5.0, 1.35), r"t_M = 2\ \mathrm{h}", pos="right", color="muted", size="footnotesize")
    c.label((5.0, 0.95), r"f = 0.106", pos="right", color="muted", size="footnotesize")
    c.label((5.0, 0.4), r"T \approx 19\ \mathrm{h}", pos="right", color=FOLLOW)
