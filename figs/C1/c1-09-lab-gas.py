"""C1, Chapter 9, fig:lab-gas (05-lab.md). Balloon width against time for the four baths. Warm rises fastest and
reaches about 11 cm; cool reaches about 6; hot rises then flattens at about 3; cold barely leaves the axis at about 1.
The numbers are made up to show the shape of the result, not measured: no data set is read."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

CODE = "C1"

# made-up: a plateau curve width(t) = cap * (1 - exp(-t / tau)) for each bath (series colour, no accent)
CURVES = [("warm", 11.0, 14.0, "series1"), ("cool", 6.0, 18.0, "series2"),
          ("hot", 3.0, 10.0, "series3"), ("cold", 1.0, 30.0, "series5")]


@figure("c1-09-lab-gas", size=(3.7, 2.7),
        alt="A chart with time in minutes across, from 0 to 60, and balloon width in centimetres up, from 0 to 12. "
            "Four curves rise from zero. The warm curve rises fastest and reaches about 11. The cool curve reaches "
            "about 6. The hot curve rises a little then flattens at about 3. The cold curve barely leaves the bottom, "
            "at about 1. The numbers are simulated.")
def lab_gas(c):
    f = ph.Frame(c, (0, 60), (0, 12), box=(0, 0, 4.2, 3.0))
    f.axes(r"\text{time}", r"\text{balloon width}", "min", "cm", xticks=(0, 20, 40, 60), yticks=(0, 4, 8, 12))
    for name, cap, tau, col in CURVES:
        at = 0.9 if name != "hot" else 0.7
        f.curve(lambda t, cap=cap, tau=tau: cap * (1 - np.exp(-t / tau)), 0, 60,
                color=col, label=rf"\text{{{name}}}", at=at, pos="above")
    c.text((2.1, -0.95), "made-up numbers", pos="below", color="muted")
