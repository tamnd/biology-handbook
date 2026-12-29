"""P1, Chapter 4, fig:p1-04-tip-strip (mech:p1-04-stacking, section 2). A shoot tip at four times: bump, leaf, bud, internode."""

import numpy as np

from _p1_04 import LEAF, SOFT, YOUNG, lead, oval, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.85
VW, VH = 1.30, 2.32
BASE = 0.55


def shoot(c, top, leaves):
    """The stem with its dome at the height `top`. leaves is a list of (side, height, length)."""
    x = VW / 2
    c.polygon(np.vstack([sh.spline([(x - 0.24, 0.04), (x - 0.23, (top - 0.25) / 2), (x - 0.20, top - 0.22), (x - 0.12, top - 0.05), (x, top), (x + 0.12, top - 0.05), (x + 0.20, top - 0.22),
                                    (x + 0.23, (top - 0.25) / 2), (x + 0.24, 0.04)], 8)]), fill=SOFT, color="ink", width=0.9)
    c.polygon(sh.spline([(x - 0.135, top - 0.085), (x - 0.07, top - 0.03), (x, top - 0.012), (x + 0.07, top - 0.03), (x + 0.135, top - 0.085), (x, top - 0.16)], 6, closed=True), fill=YOUNG, color=None)
    for m, y, long in leaves:
        r = 0.21 if y < top - 0.24 else 0.155
        a = [(x + m * (r - 0.03), y - 0.07), (x + m * (r + 0.05 + 0.10 * long), y + 0.02 + 0.2 * long), (x + m * (r + 0.02 + 0.30 * long), y + long),
             (x + m * (r - 0.00 + 0.04 * long), y + 0.10 + 0.32 * long), (x + m * (r - 0.02), y + 0.05)]
        c.polygon(sh.spline(a, 8, closed=True), fill=LEAF, color="ink", width=0.9)
    return x


@figure("p1-04-tip-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels of a shoot tip cut lengthwise. Panel a: a smooth dome with leaf 1 on the left. Panel b: a bump, leaf 2, swells on the right flank. Panel c: leaf 2 is "
            "longer, a dot for the bud stands in the angle above leaf 1, and the dome stands higher. Panel d: leaf 3 swells on the left, and between leaf 1 and leaf 2 "
            "lies a long piece of stem, the internode. A dashed line at the height of leaf 1 runs through all the panels.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, VW, 0, VH)
        c.path([(0.0, BASE), (VW, BASE)], color="muted", width=0.7, dash="dashed")
    x = shoot(a, 0.98, [(-1, BASE, 0.52)])
    say(a, 0.10, 0.92, "1")
    say(a, x + 0.18, 1.42, "dome")
    lead(a, (x + 0.12, 1.32), (x + 0.01, 0.95))
    a.caption = "one leaf"
    x = shoot(b, 1.08, [(-1, BASE, 0.62), (1, 0.86, 0.16)])
    say(b, 0.08, 0.92, "1")
    say(b, x + 0.44, 0.98, "2")
    b.caption = "a bump"
    x = shoot(d, 1.34, [(-1, BASE, 0.76), (1, 0.98, 0.42)])
    d.polygon(oval(x - 0.225, BASE + 0.13, 0.05, 0.042, 60), fill=YOUNG, color="ink", width=0.6)
    say(d, 0.08, 0.92, "1")
    say(d, x + 0.50, 1.20, "2")
    say(d, x + 0.33, 0.76, "bud", pos="right")
    lead(d, (x + 0.32, 0.76), (x - 0.18, BASE + 0.13))
    d.caption = "a leaf, a bud"
    x = shoot(e, 1.92, [(-1, BASE, 0.84), (1, 1.42, 0.62), (-1, 1.70, 0.16)])
    e.polygon(oval(x - 0.225, BASE + 0.13, 0.055, 0.045, 60), fill=YOUNG, color="ink", width=0.6)
    e.polygon(oval(x + 0.215, 1.42 + 0.13, 0.045, 0.036, 120), fill=YOUNG, color="ink", width=0.6)
    say(e, 0.08, 0.92, "1")
    say(e, x + 0.52, 1.72, "2")
    say(e, x - 0.42, 1.86, "3")
    e.arrow((x + 0.33, BASE), (x + 0.33, 1.38), color="ink", width=0.8, both=True)
    say(e, x + 0.37, 0.96, "stem", pos="right")
    e.caption = "an internode"
