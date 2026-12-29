"""B1, Chapter 8, fig:b1-08-tenths-strip (section 1). A thousand cells, a hundred, ten and one."""

import numpy as np

from _b1_08 import w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 1.55


def field(c, n, seed):
    c.view(-0.02, 1.22, -0.02, 1.22)
    c.rounded_rect(0, 0, 1.2, 1.2, 0.03, fill="white", color="ink", width=0.9)
    rs = np.random.RandomState(seed)
    pts = []
    gap = {1000: 0.024, 100: 0.05, 10: 0.2, 1: 0.1}[n]
    while len(pts) < n:
        p = rs.uniform(0.04, 1.16, 2)
        if not pts or np.min(np.sum((np.array(pts) - p) ** 2, axis=1)) > gap ** 2:
            pts.append(p)
    if n == 1:
        pts = [np.array([0.72, 0.48])]
    for p in pts:
        c.circle(tuple(p), 0.011, fill="accent", color=None)
    assert len(pts) == n


@figure("b1-08-tenths-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four square panels in a row with dots for living cells. (a) at the start 1,000 dots, a dense field; (b) after one D 100 dots; (c) after two D 10 dots; (d) after three D one dot.")
def strip(a, b, d, e):
    for c, n, seed, words in ((a, 1000, 3, "start"), (b, 100, 5, "after one $D$"), (d, 10, 8, "after two $D$"), (e, 1, 1, "after three $D$")):
        field(c, n, seed)
        c.caption = words
