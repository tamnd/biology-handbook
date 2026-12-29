"""P1, Chapter 16, fig:p1-16-spurs (section 5). Spurs of an orchid and tongues of its moths on Öland, to one scale, after Boberg and others (2014)."""

import numpy as np

from _p1_16 import GREY, PALE, SOFT, curve, head, lead, leaf, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
MM = 0.054                                  # inches for a millimetre
TOP = 2.42                                  # the mouth of the flower, the zero of the scale
SHORT, LONG = (19.2 + 23.2) / 2, (34.5 + 41.2) / 2


def orchid(c, x, y, spur):
    """A flower from the side, its mouth at (x, y); the spur hangs `spur` millimetres down."""
    long = spur * MM
    p = curve([(x, y), (x - 0.05, y - 0.12), (x - 0.09, y - 0.5 * long), (x - 0.03, y - long)], 80)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    p = p[d <= long + 1e-9]
    wide = np.interp(np.linspace(0, 1, len(p)), [0, 0.1, 0.8, 1], [0.12, 0.075, 0.085, 0.06])
    c.spline([(x - 0.42, y + 0.02), (x - 0.24, y + 0.10), (x - 0.05, y + 0.10)], color="ink", width=6.4)     # the ovary behind
    c.spline([(x - 0.42, y + 0.02), (x - 0.24, y + 0.10), (x - 0.05, y + 0.10)], color=SOFT, width=4.8)
    c.polygon(sh.tube(p, wide), fill="white", color="ink", width=1.0)
    k = int(0.72 * len(p))
    c.polygon(sh.tube(p[k:-1], wide[k:-1] * 0.72), fill=tint("water", 0.35), color=None)
    c.polygon(sh.tube(p, wide), fill=None, color="ink", width=1.0)
    leaf(c, (x + 0.02, y + 0.03), -52, 0.52, 0.10, fill="white", width=0.9, rib=False)                       # the lip
    leaf(c, (x - 0.02, y + 0.10), 150, 0.38, 0.17, fill="white", width=0.9, rib=False)
    leaf(c, (x, y + 0.10), 72, 0.44, 0.22, fill="white", width=0.9, rib=False)
    leaf(c, (x - 0.01, y + 0.12), 102, 0.44, 0.20, fill="white", width=0.9, rib=False)
    c.polygon(oval(x + 0.03, y + 0.10, 0.07, 0.10), fill=SOFT, color="ink", width=0.9)
    c.circle((x + 0.06, y + 0.12), 0.026, fill="#F5CF5C", color="ink", width=0.6)


def moth(c, x, y, tongue):
    """The head of a moth above its tongue, which hangs straight down from (x, y)."""
    c.polygon(oval(x + 0.24, y + 0.23, 0.27, 0.17, 25), fill=GREY, color="ink", width=0.9)
    c.circle((x + 0.02, y + 0.12), 0.135, fill=PALE, color="ink", width=0.9)
    c.circle((x - 0.03, y + 0.14), 0.045, fill="ink", color=None)
    c.spline([(x + 0.02, y + 0.24), (x - 0.08, y + 0.40), (x - 0.22, y + 0.50)], color="ink", width=2.0)
    c.path([(x, y), (x, y - tongue * MM)], color="ink", width=2.4)


@figure("p1-16-spurs", size=(W, H), aspect="equal",
        alt="Two flowers of an orchid in side view with a scale in millimetres. Left, grassland: a spur of about 21 millimetres hangs from the flower, and beside it is a moth "
            "tongue of 17.9 millimetres. Right, woodland: a spur of about 38 millimetres, and a moth tongue of 39.1 millimetres. Nectar fills the lowest end of each spur.")
def spurs(c):
    c.view(0, W, 0, H)
    ax = 0.42
    for v in (0, 10, 20, 30, 40):
        y = TOP - v * MM
        c.path([(ax, y), (W - 0.05, y)], color="muted", width=0.4, dash="dotted")
        c.path([(ax - 0.06, y), (ax, y)], color="ink", width=0.9)
        say(c, ax - 0.09, y, str(v), pos="left")
    c.path([(ax, TOP), (ax, TOP - 40 * MM)], color="ink", width=1.0)
    say(c, ax - 0.09, TOP + 0.24, "mm")
    for x, spur, tongue, name in ((1.22, SHORT, 17.9, "grassland"), (3.62, LONG, 39.1, "woodland")):
        head(c, x + 0.42, H - 0.12, name)
        orchid(c, x, TOP, spur)
        moth(c, x + 0.88, TOP, tongue)
    say(c, 0.98, TOP - 0.72, "spur", pos="left")
    lead(c, (0.96, TOP - 0.72), (1.10, TOP - 0.72))
    say(c, 2.24, TOP - 0.72, "tongue", pos="right")
    lead(c, (2.24, TOP - 0.72), (2.12, TOP - 0.72))
    say(c, 1.40, TOP - 1.42, "nectar", pos="right")
    lead(c, (1.40, TOP - 1.38), (1.21, TOP - 1.06))
