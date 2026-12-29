"""G2, Chapter 1, fig:g2-01-summary (summary.md). The four experiments on one page."""

import numpy as np

from _g2_01 import FAINT, WATER, head, inch, pair, phage, rod, say, tangle, tube, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58
PW, PH = 2.58, 1.74
XL, XR = 0.0, W - 2.58
YT, YB = H - 1.74, 0.0


@figure("g2-01-summary", size=(W, H), aspect="equal",
        alt="Four panels. 1928: a dead smooth cell with a broken outline and a living rough cell give a living smooth cell; something passes. 1944: a tube with white threads; protein cutters and RNA "
            "cutters leave the activity, a DNA cutter ends it. 1952: a phage on a cell with its DNA going in; 75 to 80 percent of the coat's sulfur comes off, under 1 percent reaches the offspring. "
            "1957: a rod with the RNA of strain B in a coat of strain A gives a rod with the coat of strain B.")
def summary(c):
    inch(c, W, H)
    for x, y, name in ((XL, YT, "1928  something passes"), (XR, YT, "1944  it is cut like DNA"), (XL, YB, "1952  the DNA goes in"), (XR, YB, "1957  the coat follows the RNA")):
        c.rounded_rect(x, y, x + PW, y + PH, 0.07, fill=FAINT, color=None)
        head(c, x + PW / 2, y + PH - 0.15, name)
    # 1928
    y = YT + 0.90
    pair(c, 0.38, y, 0.32, dead=True)
    say(c, 0.79, y, "+")
    pair(c, 1.12, y, 0.32, smooth=False)
    c.arrow((1.48, y), (1.80, y), color="ink", width=1.4)
    pair(c, 2.18, y, 0.32)
    say(c, 0.38, YT + 0.42, "dead")
    say(c, 0.38, YT + 0.21, "smooth")
    say(c, 1.12, YT + 0.42, "living")
    say(c, 1.12, YT + 0.21, "rough")
    say(c, 2.18, YT + 0.42, "living")
    say(c, 2.18, YT + 0.21, "smooth")
    # 1944
    x = XR
    tube(c, x + 0.38, YT + 0.20, 0.40, 1.16, 0.72, fill=WATER)
    tangle(c, x + 0.38, YT + 0.66, 0.12, 0.26, seed=8, n=5, width=1.2)
    say(c, x + 2.44, YT + 1.30, "active after it?", "left")
    for k, (a, stays) in enumerate((("protein cutter", True), ("RNA cutter", True), ("DNA cutter", False))):
        y = YT + 0.99 - 0.32 * k
        say(c, x + 0.76, y, a, "right")
        if stays:
            c.path([(x + 2.10, y - 0.01), (x + 2.16, y - 0.08), (x + 2.29, y + 0.09)], color="ink", width=1.6)
        else:
            c.path([(x + 2.11, y - 0.08), (x + 2.27, y + 0.08)], color="accent", width=2.0)
            c.path([(x + 2.11, y + 0.08), (x + 2.27, y - 0.08)], color="accent", width=2.0)
    # 1952
    c.path([(0.10, YB + 0.12), (1.12, YB + 0.12), (1.12, YB + 0.52), (0.10, YB + 0.52)], closed=True, fill=tint("wall", 0.62), color=None)
    c.path([(0.10, YB + 0.52), (1.12, YB + 0.52)], color="ink", width=1.4)
    phage(c, 0.61, YB + 0.54, 0.50, full=False, spread=0.8)
    c.spline(np.array([(0.61, 1.30), (0.52, 1.20), (0.70, 1.12), (0.56, 1.04), (0.61, 0.94), (0.61, 0.70), (0.61, 0.46), (0.48, 0.34), (0.32, 0.40), (0.24, 0.26), (0.44, 0.20), (0.66, 0.26), (0.80, 0.38), (0.96, 0.30)]) + [0, YB], color="dna", width=1.7, cap="round")
    say(c, 1.24, YB + 1.22, r"${}^{35}$S of the coat:", "right")
    say(c, 1.24, YB + 0.94, r"75 to 80\,\% comes off", "right")
    say(c, 1.24, YB + 0.66, r"under 1\,\% reaches", "right")
    say(c, 1.24, YB + 0.44, "the offspring", "right")
    # 1957
    y = YB + 0.88
    rod(c, x + 0.40, y, 0.66, 0.28, bare=0.30)
    c.arrow((x + 1.14, y), (x + 1.40, y), color="ink", width=1.4)
    rod(c, x + 1.78, y, 0.66, 0.28, dotted=True, bare=0.30)
    say(c, x + 0.60, YB + 0.48, "RNA of B")
    say(c, x + 0.60, YB + 0.26, "coat of A")
    say(c, x + 1.96, YB + 0.48, "RNA of B")
    say(c, x + 1.96, YB + 0.26, "coat of B")
