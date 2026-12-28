"""C1, Chapter 9, fig:lab-gas (05-lab.md). Balloon width against time for the four baths. Warm rises fastest and
reaches about 11 cm; cool reaches about 6; hot rises then flattens at about 3; cold barely leaves the axis at about 1.
The numbers are made up to show the shape of the result, not measured: no data set is read."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure
from bhb.figlib import physics as ph
from _c1_09 import numbers

CODE = "C1"

# made-up: a plateau curve width(t) = cap * (1 - exp(-t / tau)) for each bath (series colour, no accent)
CURVES = [("warm", 11.0, 14.0, "series1"), ("cool", 6.0, 18.0, "series2"),
          ("hot", 3.0, 10.0, "series3"), ("cold", 1.0, 30.0, "series5")]


@figure("c1-09-lab-gas", size=(3.75, 2.7),
        alt="A chart with time in minutes across, from 0 to 60, and balloon width in centimetres up, from 0 to 12. "
            "Four curves rise from zero. The warm curve rises fastest and reaches about 11. The cool curve reaches "
            "about 6. The hot curve rises a little then flattens at about 3. The cold curve barely leaves the bottom, "
            "at about 1. The numbers are simulated.")
def lab_gas(c):
    f = plot_in(c, 3.75, 2.7, (0, 60), (0, 12), "time (min)", "balloon width (cm)", right=0.5, xticks=(0, 20, 40, 60), yticks=(0, 4, 8, 12))
    t = np.linspace(0, 60, 80)
    for name, cap, tau, col in CURVES:
        w = cap * (1 - np.exp(-t / tau))
        c.spline(f.pts(t, w), color=col, width=1.6)
        c.text(f.pts([60], [w[-1]])[0], name, pos="right", color=col)
    c.text(f.pts([1.5], [11.4])[0], "made-up numbers", pos="right", color="muted", gap=0)
