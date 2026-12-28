"""L5, Chapter 10, fig:l5-10-growth (04-lichens-air-and-time.md). Growth at the edge of crust lichens, in mm a year.

The numbers are from Table 1 of Armstrong and Bradwell (2010), refs/armstrong2010.yaml: annual radial growth, measured directly.
"""

import numpy as np

from _l5_10 import CODE, FAINT, MID, SOFT, head, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.95
# place, lowest and highest value (mm a year), row
MAP = [("Greenland", 0.05, 0.10), ("Labrador, Canada", 0.05, 0.29), ("Scotland", 0.09, 0.50), ("north Wales", 0.03, 0.94)]
STONES = ("gravestones, north Wales", 0.67, 0.81)
OTHER = [("a wall crust, Leeds", 2.84, 6.05)]
SLOW = ("Colorado, another crust", 0.006)
assert all(a < b for _, a, b in [*MAP, STONES, *OTHER])
X0, X1 = 2.05, W - 0.12
LO, HI = -2.5, 1.0


def px(v):
    return X0 + (np.log10(v) - LO) / (HI - LO) * (X1 - X0)


@figure("l5-10-growth", size=(W, H), aspect="equal",
        alt="A chart of growth at the edge of crust lichens, in millimetres a year, on a scale in steps of ten from 0.01 to 10. Colorado 0.006, left of the first "
            "mark. Yellow map lichen: Greenland 0.05 to 0.1, Labrador 0.05 to 0.29, Scotland 0.09 to 0.50, north Wales 0.03 to 0.94, on gravestones in north Wales "
            "0.67 to 0.81. A wall crust in Leeds 2.84 to 6.05.")
def growth(c):
    c.view(0, W, 0, H)
    base, top, step = 0.62, H - 0.08, 0.32
    for v, words in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10")):
        c.path([(px(v), base), (px(v), top)], color="muted", width=0.6)
        c.path([(px(v), base), (px(v), base - 0.05)], color="ink", width=1.0)
        say(c, px(v), base - 0.17, words)
    c.path([(X0, base), (X1, base)], color="ink", width=1.1)
    say(c, (X0 + X1) / 2, 0.12, "growth at the edge, mm a year")
    rows = [(SLOW[0], SLOW[1], None, "ink"), *[(n, a, b, "ink") for n, a, b in MAP], (*STONES, "accent"), *[(n, a, b, "ink") for n, a, b in OTHER]]
    for i, (name, a, b, col) in enumerate(rows):
        y = top - 0.16 - step * i
        say(c, X0 - 0.10, y, name, pos="left", color=col)
        if b is None:
            c.circle((px(a), y), 0.055, fill=MID, color="ink", width=0.9)
        else:
            c.polygon([(px(a), y - 0.075), (px(b), y - 0.075), (px(b), y + 0.075), (px(a), y + 0.075)], fill="accent" if col == "accent" else MID, color="ink", width=0.9)
