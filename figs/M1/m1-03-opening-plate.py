"""M1, Chapter 3, fig:m1-03-opening-plate. A sheet of filter paper with spots, and the two chains of insulin."""

import numpy as np
from _m1_03 import CODE, PALE, chain, inch  # noqa: F401
from bhb.figlib import BACK, FILL, figure, tint


@figure(
    "m1-03-opening-plate",
    size=(5.29, 3.5),
    alt=(
        "A large sheet of filter paper hangs from a glass rod by two clips. In one corner is a small cross "
        "where a drop was set down. Sixteen oval spots in pale purple lie over the sheet at different heights "
        "and distances. One more spot is cut out, and the small piece of paper lies beside the sheet. Below "
        "the sheet run two chains of round beads, one with 21 beads and one with 30. Two short lines join the "
        "chains, and a third line joins two beads of the shorter chain."
    ))
def opening_plate(c):
    inch(c)
    c.segment((0.35, 3.3), (4.55, 3.3), color="muted", width=4.0)
    c.rounded_rect(0.75, 1.1, 4.15, 3.22, 0.02, fill="#FBF8F0", color="muted", width=0.9, layer=FILL)
    for x in (1.25, 3.65):
        c.rounded_rect(x - 0.07, 3.08, x + 0.07, 3.38, 0.03, fill=tint("muted", 0.4), color="ink", width=0.8)
    c.segment((0.9, 1.27), (1.04, 1.27), width=0.9)
    c.segment((0.97, 1.2), (0.97, 1.34), width=0.9)
    spots = [
        (1.2, 1.5, 0.1, 0.07, 10), (1.42, 1.95, 0.12, 0.08, -15), (1.35, 2.45, 0.08, 0.1, 0), (1.72, 1.42, 0.13, 0.07, 5),
        (1.85, 1.78, 0.09, 0.08, 0), (1.92, 2.3, 0.14, 0.08, 20), (1.7, 2.8, 0.1, 0.07, -10), (2.3, 1.55, 0.1, 0.09, 0),
        (2.42, 2.02, 0.12, 0.08, -20), (2.62, 1.96, 0.09, 0.07, 15), (2.4, 2.62, 0.13, 0.09, 10), (2.95, 1.45, 0.11, 0.07, 0),
        (3.02, 2.45, 0.09, 0.11, 0), (3.2, 1.86, 0.13, 0.08, 12), (3.55, 2.25, 0.1, 0.08, -8), (3.75, 2.78, 0.12, 0.08, 15),
    ]

    def oval(x, y, a, b, turn, **kw):
        t = np.linspace(0, 2 * np.pi, 24, endpoint=False)
        u, v, s = a * np.cos(t), b * np.sin(t), np.radians(turn)
        c.spline(np.stack([x + u * np.cos(s) - v * np.sin(s), y + u * np.sin(s) + v * np.cos(s)], axis=1), closed=True, **kw)

    for k, s in enumerate(spots):
        oval(*s, fill=tint("protein", (0.55, 0.7, 0.62)[k % 3]), color=None)
    # the hole, and the piece with its spot beside the sheet
    hole = np.array([(-0.17, -0.13), (0.15, -0.15), (0.18, 0.12), (-0.14, 0.15)])
    c.polygon(hole + (3.12, 2.88), fill="white", color="muted", width=0.8)
    c.polygon(hole @ [[0.94, 0.34], [-0.34, 0.94]] + (4.72, 1.55), fill="#FBF8F0", color="muted", width=0.9)
    oval(4.72, 1.55, 0.1, 0.07, 25, fill=tint("protein", 0.55), color=None)
    step = 0.17
    a = chain(c, 0.0, 0.62, "." * 21, step, 0.07, fill=tint("protein", 0.75))
    b = chain(c, 0.0, 0.14, "." * 30, step, 0.07, fill=tint("protein", 0.4))
    for p, q in ((a[6], b[6]), (a[19], b[18])):
        c.segment(p, q, color="accent", width=1.8, layer=BACK)
    x0, x1, y = a[5][0], a[10][0], a[0][1]
    c.polyline([(x0, y + 0.07), (x0, y + 0.2), (x1, y + 0.2), (x1, y + 0.07)], color="accent", width=1.8)
