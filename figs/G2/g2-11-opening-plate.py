"""G2, Chapter 11, fig:g2-11-opening-plate (index.md). A tadpole, a piece of its gut, one orange nucleus, and a frog. A drawing; the parts have different scales."""

import numpy as np

from _g2_11 import donor, inch, tadpole
from bhb.figlib import BACK, FILL, MARK, bio, figure, tint

W, H = 5.29, 2.85


@figure("g2-11-opening-plate", size=(W, H),
        alt="Left, a swimming tadpole seen from the side, with a coiled gut in its round belly. A thin frame marks a piece of the gut. Middle, the frame enlarged: five tall gut cells side by side "
            "with a fringe on top, and one of their nuclei in orange. An arrow leads from this nucleus to the right, to an adult frog with claws on its hind feet, seen from above.")
def plate(c):
    inch(c, W, H)
    mid = tadpole(c, 0.10, 2.06, 2.05)
    f = 0.10
    p = mid + (0.0, -0.10)
    c.path([(p[0] - f, p[1] - f), (p[0] + f, p[1] - f), (p[0] + f, p[1] + f), (p[0] - f, p[1] + f)], closed=True, color="ink", width=1.0, layer=MARK)
    x0, y0, x1, y1 = 1.02, 0.12, 2.86, 1.50
    c.segment((p[0] - f, p[1] - f), (x0, y0), color="muted", width=0.7)
    c.segment((p[0] + f, p[1] + f), (x1, y1), color="muted", width=0.7)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.0, fill="white", layer=BACK)
    wide = 0.33
    for k in range(5):
        a = x0 + 0.095 + k * wide
        c.rounded_rect(a, y0 + 0.12, a + wide, y1 - 0.24, 0.05, fill=tint("series2", 0.86), color="ink", width=0.9, layer=FILL)
        for x in np.linspace(a + 0.03, a + wide - 0.03, 10):
            c.segment((x, y1 - 0.24), (x, y1 - 0.13), color="ink", width=0.7)
        x, y = a + wide / 2, y0 + 0.42 + 0.03 * (k % 2)
        if k == 4:
            donor(c, x, y, 0.11)
        else:
            c.circle((x, y), 0.11, fill=tint("series1", 0.60), color="series1", width=0.9)
        for d in (0.24, 0.40, 0.53):
            c.circle((x + 0.05 * (-1) ** k, y + d), 0.03, fill=tint("energy", 0.7), color=tint("energy", 0.3), width=0.4)
    c.spline([(x1 - 0.14, y0 + 0.50), (2.95, 1.00), (2.98, 1.58), (3.24, 1.93), (3.74, 1.93)], color="series2", width=2.2, arrow="->", layer=MARK)
    bio.frog(c, at=(4.17, 1.40), level=3, long=1.16)
