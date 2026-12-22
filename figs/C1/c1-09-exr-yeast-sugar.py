"""C1, Chapter 9, fig:exr-yeast-sugar (exercises.md). Gas made in one hour against the sugar added. The curve rises
steeply, bends near 8 g and runs flat at about 11 cm: more sugar helps until something else runs short. The two read
points are about 4 cm at 2 g and about 8 cm at 4 g. The numbers are made up for the exercise: no data set is read."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

CODE = "C1"

# made-up shape, laid out through control points so the two read points sit on it (no formula, no data set)
SUGAR = [0, 2, 4, 6, 8, 12, 16, 20]
GAS = [0, 4, 8, 9.8, 10.6, 11, 11, 11]


@figure("c1-09-exr-yeast-sugar", size=(3.47, 2.7),
        alt="A chart with sugar added in grams across, from 0 to 20, and gas in one hour in centimetres of balloon "
            "width up, from 0 to 12. A curve rises steeply from zero, bends over near 8 grams, and runs flat at about "
            "11 centimetres beyond it.")
def exr_yeast_sugar(c):
    f = ph.Frame(c, (0, 20), (0, 12), box=(0, 0, 3.0, 3.0))
    f.axes(r"\text{sugar added}", r"\text{gas in one hour}", "g", "cm",
           xticks=(0, 4, 8, 12, 16, 20), yticks=(0, 4, 8, 12))
    c.spline(f.pts(SUGAR, GAS), color="accent", width=1.8)
    f.point(2, 4, color="ink")
    f.point(4, 8, color="ink")
    c.text((1.5, -0.95), "made-up numbers", pos="below", color="muted")
