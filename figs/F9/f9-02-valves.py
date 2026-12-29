"""F9, Chapter 2, fig:f9-02-valves. The test of a valve with two fingers, after the plate of 1628, with the heart at the top."""

import math

from _f9_02 import CODE, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
XL, XR, YV = 1.7, 3.1, 3.3
XM = (XL + XR) / 2
Y0, Y1 = 0.9, 5.9
BLOOD = tint("ink", 0.45)


def tube(c, full, swollen=False, open_=True):
    """The vein with blood in the pieces `full`, its walls and its valve."""
    for lo, hi in full:
        c.polygon([(XL, lo), (XR, lo), (XR, hi), (XL, hi)], fill=BLOOD, color=BLOOD, width=0.2)
    if swollen:
        lo, hi, n = YV, 4.8, 24
        bulge = [(0.42 * math.sin(math.pi * k / n) ** 0.8, lo + (hi - lo) * k / n) for k in range(n + 1)]
        c.polygon([(XL - d, y) for d, y in bulge] + [(XR + d, y) for d, y in reversed(bulge)], fill=BLOOD, color=BLOOD,
                  width=0.2)
        c.path([(XL - d, y) for d, y in bulge], color="ink", width=1.3)
        c.path([(XR + d, y) for d, y in bulge], color="ink", width=1.3)
        walls = [(Y0, YV), (4.8, Y1)]
    else:
        walls = [(Y0, Y1)]
    for x in (XL, XR):
        for lo, hi in walls:
            c.segment((x, lo), (x, hi), color="ink", width=1.3)
    tip = 0.3 if open_ else 0.0
    c.segment((XL, YV), (XM - tip, YV + 0.62), color="accent", width=2.2)
    c.segment((XR, YV), (XM + tip, YV + 0.62), color="accent", width=2.2)


def finger(c, y, side):
    """A finger as a plain bar that comes from the left (-1) or the right (1)."""
    if side < 0:
        c.rounded_rect(0.1, y - 0.3, XR + 0.1, y + 0.3, 0.25, color="ink", fill="light", width=1.0)
    else:
        c.rounded_rect(XL - 0.1, y - 0.3, 4.7, y + 0.3, 0.25, color="ink", fill="light", width=1.0)


@figure("f9-02-valves", size=(w(1), 2.5), panels=4, cols=4, aspect="equal",
        alt="Four panels, each with a vein as an upright tube, the heart at the top, the hand at the bottom, and a "
            "valve of two flaps that open upward. Panel a: the tube is full. Panel b: a finger closes the tube below, "
            "and it is empty up to the valve. Panel c: a second finger pushes down, and the tube is swollen above the "
            "closed valve and empty below it. Panel d: the fingers are gone, and blood comes up from below.")
def strip(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 4.8, 0, 6.8)
        words(p, XM, 6.4, ["heart"])
        words(p, XM, 0.4, ["hand"])
    tube(a, [(Y0, Y1)])
    tube(b, [(Y0, 1.7), (YV, Y1)], open_=False)
    finger(b, 1.7, -1)
    tube(c, [(Y0, 1.7), (YV, Y1)], swollen=True, open_=False)
    finger(c, 1.7, -1)
    finger(c, 5.3, 1)
    c.arrow((4.1, 4.85), (4.1, 3.9), color="accent", width=1.6)
    tube(d, [(Y0, Y1)])
    d.arrow((XM, 1.1), (XM, 3.0), color="white", width=2.4)
    for p, t in zip((a, b, c, d), ("the vein is full", "pressed empty", "pushed down", "let go")):
        p.caption = t
