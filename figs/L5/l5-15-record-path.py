"""L5, Chapter 15, fig:l5-15-record-path (02-from-hedge-to-study.md). The way of one record in five panels, one for each step of mech:l5-15-path.
The cards and the points stand for no real data."""

import numpy as np

from _l5_15 import CODE, FAINT, GREY, LIGHTLEAF, PAPER, box, leafy, orange_tip, w, writing  # noqa: F401
from bhb.figlib import figure

PANELS = 5


def photo(p, x, y, s):
    p.polygon(box(x - s / 2, y - s / 2, x + s / 2, y + s / 2), fill=LIGHTLEAF, color="ink", width=1.0)
    orange_tip(p, x, y - 0.03 * s, 0.86 * s, 0.15, 0.7)


@figure("l5-15-record-path", size=(w(1), 1.62), panels=5,
        alt="Five panels. Panel 1, write: a notebook page beside a hedge with a white butterfly. Panel 2, send: a phone with the picture of the butterfly and an arrow "
            "upwards. Panel 3, check: the same picture with two speech bubbles, and in each a tick. Panel 4, join: a stack of many cards, one of them red. Panel 5, use: a "
            "chart with many grey points and one red point.")
def record_path(p1, p2, p3, p4, p5):
    for p in (p1, p2, p3, p4, p5):
        p.view(0, 1, 0, 1.2)
    leafy(p1, 0.02, 0.98, 0.04, 0.42, seed=3, r=0.075, k=0.8)
    orange_tip(p1, 0.28, 0.80, 0.50, 0.35, 0.8)
    p1.polygon(np.array([(0.54, 0.26), (0.94, 0.22), (0.98, 0.88), (0.58, 0.92)]), fill=PAPER, color="ink", width=1.1)
    for k in range(4):
        p1.segment((0.63, 0.80 - 0.13 * k), (0.90, 0.775 - 0.13 * k), color="muted", width=1.3)
    p1.caption = "write"

    p2.rounded_rect(0.24, 0.06, 0.76, 0.86, 0.06, color="ink", width=1.4, fill="white")
    photo(p2, 0.50, 0.50, 0.40)
    p2.segment((0.42, 0.15), (0.58, 0.15), color="ink", width=1.4)
    p2.arrow((0.50, 0.92), (0.50, 1.18), color="ink", width=1.6)
    p2.caption = "send"

    photo(p3, 0.50, 0.29, 0.48)
    for x0, x1, tail in ((0.03, 0.45, [(0.22, 0.72), (0.33, 0.72), (0.36, 0.58)]), (0.55, 0.97, [(0.67, 0.72), (0.78, 0.72), (0.64, 0.58)])):
        p3.rounded_rect(x0, 0.72, x1, 1.10, 0.06, color="ink", width=1.1, fill="white")
        p3.polygon(tail, fill="white", color="ink", width=1.1)
        p3.segment((tail[0][0] + 0.012, 0.722), (tail[1][0] - 0.012, 0.722), color="white", width=2.2)
        m = (x0 + x1) / 2
        p3.path([(m - 0.10, 0.92), (m - 0.03, 0.83), (m + 0.11, 1.01)], color="accent", width=2.2)
    p3.caption = "check"

    for k in range(9):
        x, y = 0.05 + 0.036 * k, 0.06 + 0.082 * k
        own = k == 5
        p4.polygon(box(x, y, x + 0.60, y + 0.40), fill="accent" if own else "white", color="ink", width=1.0)
        if k == 8:
            writing(p4, x + 0.08, x + 0.52, y + 0.30, 3, step=0.10, width=1.3)
    p4.caption = "join"

    p5.path([(0.10, 1.10), (0.10, 0.12), (0.96, 0.12)], color="ink", width=1.3)
    rng = np.random.default_rng(5)
    for x in np.linspace(0.18, 0.92, 22):
        p5.circle((x, 0.96 - 0.72 * (x - 0.15) + rng.normal(0, 0.07)), 0.024, fill=GREY, color=None)
    p5.circle((0.47, 0.86), 0.042, fill="accent", color=None)
    p5.caption = "use"
