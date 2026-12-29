"""M1, Chapter 5, fig:m1-05-lid-strip (section 6). One round of adenylate kinase in four steps, from entries 4AKE (open) and 1AKE (shut)."""

import numpy as np

from _m1_05 import atoms, head, inch, kinase, nucleotide, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.58
S = 0.0315
R = 0.04            # the radius of a phosphate


@figure("m1-05-lid-strip", size=(W, H), aspect="equal",
        alt="Four numbered drawings of adenylate kinase as a ribbon in three shades. 1: open, with the lid standing up at the left and the second flap at the "
            "right, and a wide empty cleft between them. 2: the same, with ATP near the lid and the shorter AMP near the other flap. 3: closed, both flaps folded "
            "over the cleft, and the two small molecules end to end inside. 4: open again, with two ADP of equal size leaving.")
def strip(c):
    inch(c, W, H)
    left, right, top, low = 1.32, 3.98, 2.62, 0.84
    kinase(c, "4AKE", (left, top), S)
    head(c, 0.10, 3.42, "1")
    say(c, 0.40, 2.56, "lid")
    say(c, 2.06, 3.10, "flap", pos="right")
    say(c, 0.72, 1.96, "core", pos="left")
    page = kinase(c, "4AKE", (right, top), S)
    head(c, 2.76, 3.42, "2")
    nucleotide(c, 3.65, 3.14, 3)
    say(c, 3.72, 3.36, "ATP")
    nucleotide(c, 4.06, 2.95, 1, -1)
    say(c, 4.14, 3.32, "AMP")
    kinase(c, "1AKE", (left, low), S)
    head(c, 0.10, 1.64, "3")
    el, xyz = atoms("1AKE", "AP5")
    q = page(xyz)[[e == "P" for e in el]]
    x, y = q.mean(0) - (right - left, top - low)
    tilt = 14
    u = np.array([np.cos(np.radians(tilt)), np.sin(np.radians(tilt))]) * R
    nucleotide(c, *(np.array([x, y]) - 5.5 * u), 3, 1, tilt=tilt)
    nucleotide(c, *(np.array([x, y]) + 5.5 * u), 1, -1, tilt=tilt)
    kinase(c, "4AKE", (right, low), S)
    head(c, 2.76, 1.64, "4")
    nucleotide(c, 3.63, 1.36, 2)
    nucleotide(c, 4.16, 1.36, 2, -1)
    for x in (3.73, 4.06):
        c.arrow((x, 1.45), (x, 1.72), color="ink", width=1.2)
    say(c, 4.22, 1.64, "two ADP", pos="right")
