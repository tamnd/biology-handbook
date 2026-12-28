"""L5, Chapter 10, fig:l5-10-moss-strip (02-a-moss-dry-and-wet.md). One moss stem from dry to at work."""

import numpy as np

from _l5_10 import CODE, GREY, PALE, closed, moss, put, say, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:l5-10-moss-wakes


def drop(p, x, y, s):
    p.polygon(closed((0, 1.25), (0.05, 1.05), (0.36, 0.45), (0.5, 0.0), (0.36, -0.38), (0.0, -0.52), (-0.36, -0.38), (-0.5, 0.0), (-0.36, 0.45), (-0.05, 1.05), n=4) * s + np.array([x, y]), fill="white", color="accent", width=1.2)


@figure("l5-10-moss-strip", size=(w(1), 1.85), panels=4,
        alt="Four panels with the same moss stem. Panel 1, dry: pale leaves folded against a thin stem. Panel 2, water: the same folded stem with drops between the "
            "leaves. Panel 3, open: the leaves are darker and stand out from the stem. Panel 4, at work: the open stem, with an arrow marked carbon dioxide that "
            "points to it and three small arrows of light from above.")
def strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(0, 1, 0, 1.25)
        p.path([(0.12, 0.10), (0.88, 0.10)], color="muted", width=1.6)
    moss(p1, put(0.5, 0.10, 0.88), open=0.0, fill=PALE)
    p1.caption = "dry"
    moss(p2, put(0.5, 0.10, 0.88), open=0.12, fill=PALE)
    for x, y, s in ((0.38, 0.36, 0.085), (0.62, 0.50, 0.085), (0.38, 0.66, 0.085), (0.62, 0.80, 0.085), (0.24, 1.02, 0.10), (0.77, 1.08, 0.10)):
        drop(p2, x, y, s)
    p2.caption = "water"
    moss(p3, put(0.5, 0.10, 0.88), open=1.0, fill=GREY)
    p3.caption = "open"
    moss(p4, put(0.62, 0.10, 0.88), open=1.0, fill=GREY)
    for x in (0.45, 0.63, 0.81):
        p4.arrow((x + 0.03, 1.24), (x - 0.03, 1.10), color="ink", width=1.0)
    p4.arrow((0.03, 0.46), (0.30, 0.46), color="accent", width=2.0)
    say(p4, 0.15, 0.66, r"$\mathrm{CO_2}$", color="accent")
    p4.caption = "at work"
