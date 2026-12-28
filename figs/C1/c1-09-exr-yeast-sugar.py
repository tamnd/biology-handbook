"""C1, Chapter 9, fig:exr-yeast-sugar (exercises.md). Gas made in one hour against the sugar added. The curve rises
steeply, bends near 8 g and runs flat at about 11 cm: more sugar helps until something else runs short. The two read
points are about 4 cm at 2 g and about 8 cm at 4 g. The numbers are made up for the exercise: no data set is read."""

import numpy as np

from _c1_kit import lines, plot_in
from bhb.figlib import figure
from bhb.figlib import physics as ph
from _c1_09 import numbers

CODE = "C1"

# made-up shape, laid out through control points so the two read points sit on it (no formula, no data set)
SUGAR = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 20]
GAS = [0, 2, 4, 6.1, 8, 9.3, 10.1, 10.6, 10.85, 10.95, 11, 11, 11, 11]


@figure("c1-09-exr-yeast-sugar", size=(3.6, 2.6),
        alt="A chart with sugar added in grams across, from 0 to 20, and gas in one hour in centimetres of balloon "
            "width up, from 0 to 12. A curve rises steeply from zero, bends over near 8 grams, and runs flat at about "
            "11 centimetres beyond it.")
def exr_yeast_sugar(c):
    f = plot_in(c, 3.6, 2.6, (0, 20), (0, 12), "sugar added (g)", "gas in one hour (cm)", xticks=(0, 4, 8, 12, 16, 20), yticks=(0, 4, 8, 12))
    c.spline(f.pts(SUGAR, GAS), color="accent", width=1.8)
    for p in ((2, 4), (4, 8)):
        f.point(*p, color="ink")
    lines(c, f.pts([14], [5])[0], r"made-up\\numbers", color="muted")
