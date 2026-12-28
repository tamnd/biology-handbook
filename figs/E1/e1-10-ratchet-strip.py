"""E1, Chapter 10, fig:e1-10-ratchet-strip (04-the-ratchet.md). The classes of a population by the number of harmful
mutations. The panels match the steps of mech:e1-10-ratchet. Our own drawing."""

import math

from _e1_10 import CODE, GREY, bar, bend, num, sheet, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e1-10-ratchet
X0, DX, BASE = 0.35, 0.42, 0.95


def hill(first):
    """Heights of the classes 0 to 6: a Poisson shape that begins at the class `first`, with its peak two steps on."""
    mean, scale = 2.4, 6.2
    return [0.0 if k < first else scale * math.exp(-mean) * mean ** (k - first) / math.factorial(k - first)
            for k in range(7)]


def cross(p, k):
    x, y, r = X0 + DX * k, BASE + 0.2, 0.1
    p.segment((x - r, y - r), (x + r, y + r), color="accent", width=1.6)
    p.segment((x - r, y + r), (x + r, y - r), color="accent", width=1.6)


@figure("e1-10-ratchet-strip", size=(w(1), 1.85), panels=4, cols=4,
        alt="Four small bar charts, all with the number of harmful mutations from 0 to 6 along the bottom and the "
            "number of individuals as the height. Panel a, all classes: a hill of bars with a short coloured bar "
            "at 0. Panel b, the best is lost: the place at 0 is empty and marked with a cross, and the hill "
            "begins at 1. Panel c, one step more: the places at 0 and 1 are empty, and the hill has moved to the "
            "right. Panel d, with sex: the hill begins at 1, and a curved arrow leads from bar 1 back to a short "
            "coloured bar at 0.")
def ratchet_strip(p1, p2, p3, p4):
    for p, first, cap in ((p1, 0, "all classes"), (p2, 1, "the best is lost"), (p3, 2, "one step more"),
                          (p4, 1, "with sex")):
        sheet(p, 3.2, 3.5)
        p.segment((0.08, BASE), (3.15, BASE), color="ink", width=0.9)
        for k, h in enumerate(hill(first)):
            if h:
                bar(p, X0 + DX * k, BASE, BASE + h, 0.32, fill="accent" if k == 0 else GREY)
            num(p, X0 + DX * k, BASE - 0.28, k)
        words(p, 1.6, 0.22, "harmful mutations", color="mutedtext")
        p.caption = cap
    cross(p2, 0)
    cross(p3, 0)
    cross(p3, 1)
    bar(p4, X0, BASE, BASE + 0.4, 0.32, fill="accent")
    top = BASE + hill(1)[1]
    p4.path(bend((X0 + DX, top + 0.08), (X0 + 0.5 * DX, top + 1.1), (X0, BASE + 0.5)), color="accent", width=1.3,
            arrow="->")
