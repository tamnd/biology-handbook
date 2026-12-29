"""E4, Chapter 6, fig:e4-06-size-and-growth (04-the-oval-in-the-sandstone.md). Length and width of 538 Dickinsonia, and where it grew.

(a) reads data/E4/dickinsonia-size, the measurements of Evans, Droser and Gehling (2017), CC BY 4.0. The line is the least-squares
line. (b) follows Evans, Gehling, Erwin and Droser (2021): new units at the back end."""

import csv

import numpy as np

from _e4_06 import CODE, SIZES, dickinsonia, lead, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

W, H = w(1), 3.3
with SIZES.open() as fh:
    XY = np.array([[float(r["length_mm"]), float(r["width_mm"])] for r in csv.DictReader(fh)])
SLOPE, BASE = np.polyfit(XY[:, 0], XY[:, 1], 1)


@figure("e4-06-size-and-growth", size=(W, H), aspect="equal",
        alt="Left, a plot of the width against the length of 538 fossils, in millimetres. The dots lie close to a straight line from near zero to a length of 140 and a width of about 120;"
            " most of them are shorter than 40. Right, a fossil with a small one beside it. In the large one the last narrow units at the back are tinted, with the label new units, and"
            " the front unit has the label oldest part.")
def size(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 150), (0, 150), box=(0.5, 0.72, 2.75, 2.97))
    f.axes("", "", over=0.08, xticks=[0, 50, 100, 150], yticks=[0, 50, 100, 150])
    say(c, 1.62, 0.42, "length (mm)")
    say(c, 0.2, 3.2, "width (mm)", pos="right")
    for x, y in XY:
        c.circle(tuple(f(x, y)), 0.017, fill="series1", color=None, n=12)
    f.curve(lambda v: BASE + SLOPE * v, color="ink", width=1.0, dash="dashed")
    say(c, 1.62, 0.14, "(a)~538 fossils")
    x, y, s = 4.2, 1.72, 1.7
    dickinsonia(c, x, y, s, n=30, mark_last=tint("series2", 0.3), mark_front=tint("series3", 0.5), fine=0.4)
    say(c, 4.2, 2.92, "front unit")
    lead(c, (4.2, 2.82), (4.2, 2.48))
    say(c, 4.2, 0.55, "new units")
    lead(c, (4.2, 0.66), (4.2, 0.9))
    say(c, 4.2, 0.14, "(b)~where it grew")
