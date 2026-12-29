"""F5, Chapter 13, fig:f5-13-front (03-growth-joins-the-mixing.md). A front at five times, worked out from the equation
of the chapter with r = 1.1 per year and D = 27.5 square kilometres per year."""

import numpy as np

from _f5_13 import CODE, HERE, Plot, front, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.75
YEARS = (5, 10, 15, 20, 25)


@figure("f5-13-front", size=(W, H), aspect="equal",
        alt="Density as a share of the limit, from 0 to 1, against the distance along a line from 0 to 280 km. Five curves"
            " of the same S-shape, high on the left and falling to zero, stand one behind the other for the years 5, 10,"
            " 15, 20 and 25. They cross one half at 38, 86, 138, 190 and 244 km. A dashed line marks one half.")
def running_front(c):
    c.view(0, W, 0, H)
    p = Plot(c, (0, 280), (0, 1), (0.45, 0.52, 5.05, 2.2))
    p.axes((0, 50, 100, 150, 200, 250), (0, 0.5, 1), "distance along a line in km", "density as a share of the limit $K$")
    p.line((0, 280), (0.5, 0.5), color="muted", width=0.8, dash="dashed")
    x, rows = front(YEARS)
    for year, n in zip(YEARS, rows, strict=True):
        keep = x <= 280
        p.line(x[keep][::4], n[keep][::4], color=HERE, width=1.4)
        half = float(np.interp(-0.27, -n, x))
        c.text(p(half + 3, 0.27), f"year {year}", pos="right")
