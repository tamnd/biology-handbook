"""L5, Chapter 15, fig:l5-15-opening-plate (index.md). A museum drawer with six horned larks, after the birds of refs/dubay2017.yaml.
The years on the labels are invented and lie in the span of the study."""

import numpy as np

from _l5_15 import BIRD, CODE, FAINT, OLD, TAIL, WING, WOOD, box, lark, put, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.45
YEARS = [1905, 1907, 1909, 1996, 2003, 2008]
SOOT = [0.50, 0.42, 0.47]


@figure("l5-15-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of an open museum drawer seen from above. Six small birds lie on their backs in one row, heads up, each with a paper label tied to its legs. The three "
            "on the left have dark grey breasts and bellies, and their labels say 1905, 1907 and 1909. The three on the right have pale bellies, and their labels say 1996, "
            "2003 and 2008.")
def opening(c):
    c.view(0, W, 0, H)
    c.polygon(box(0.01, 0.22, W - 0.01, H - 0.01), fill=WOOD, color="ink", width=1.2)
    x0, x1, y0, y1 = 0.13, W - 0.13, 0.36, H - 0.13
    c.polygon(box(x0, y0, x1, y1), fill=FAINT, color="ink", width=1.0)
    for a, b in (((0.01, H - 0.01), (x0, y1)), ((W - 0.01, H - 0.01), (x1, y1)), ((0.01, 0.22), (x0, y0)), ((W - 0.01, 0.22), (x1, y0))):
        c.segment(a, b, color="ink", width=0.8)
    c.polygon(box(W / 2 - 0.42, 0.02, W / 2 + 0.42, 0.22), fill=tint("ink", 0.6), color="ink", width=1.0)
    step = (x1 - x0) / 6
    for i, year in enumerate(YEARS):
        x = x0 + step * (i + 0.5)
        y = 2.06 + 0.02 * (-1) ** i
        for part in (BIRD, WING, WING * [-1, 1], np.array(TAIL)):
            c.polygon(put(x + 0.055, y - 0.045, 2.05)(part), fill=tint("muted", 0.72), color=None)
        dirty = i < 3
        lark(c, x, y, 2.05, belly=tint("ink", SOOT[i]) if dirty else tint("membrane", 0.92), throat=tint("ink", 0.62) if dirty else tint("membrane", 0.86))
        top = 0.86
        c.path([(x + 0.03, y - 0.66), (x + 0.16, y - 0.90), (x + 0.02, top - 0.05)], color="ink", width=0.8)
        c.polygon([(x - 0.31, 0.47), (x + 0.31, 0.47), (x + 0.31, top - 0.08), (x + 0.23, top), (x - 0.23, top), (x - 0.31, top - 0.08)],
                  fill=OLD if dirty else "white", color="ink", width=0.9)
        c.circle((x + 0.02, top - 0.06), 0.025, fill="white", color="ink", width=0.7)
        say(c, x, 0.63, str(year))
