"""P1, Chapter 13, fig:p1-13-climbers (06-twiners-and-tendrils.md). A bean that winds round a pole as a right-handed screw, and a tendril whose coil turns both ways."""

import math

import numpy as np

from _p1_13 import LEAF, STEM, bent, blade, coil, lead, line, rod, say, three, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.25


def cucumber_leaf(c, at, angle, s):
    """A broad leaf with five corners on a stalk."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    q = np.asarray(at, float) + d * 0.35 * s
    c.path([at, q], color="ink", width=1.5)
    out = [(0.0, 0.0), (-0.14, 0.24), (0.06, 0.52), (0.36, 0.40), (0.62, 0.44), (0.72, 0.22), (1.0, 0.0), (0.72, -0.22), (0.62, -0.44), (0.36, -0.40), (0.06, -0.52), (-0.14, -0.24)]
    c.polygon(sh.place(out, q, angle, s), fill=LEAF, color="ink", width=0.9)
    for e in ((0.92, 0), (0.56, 0.38), (0.56, -0.38), (0.04, 0.44), (0.04, -0.44)):
        c.path(sh.place([(0, 0), e], q, angle, s), color="ink", width=0.45)


@figure("p1-13-climbers", size=(W, H), aspect="equal",
        alt="Two drawings. On the left a bean shoot winds round a pole as a right-handed screw: in front of the pole the stem rises from the lower left to the upper right. Its "
            "free end hangs out, and a dashed ellipse with an arrow shows its circle. On the right a cucumber stem sends out a tendril whose end is hooked round a wire. Between "
            "stem and wire the tendril is coiled, one way in the first half and the other way in the second half, with a short straight piece between them.")
def climbers(c):
    c.view(0, W, 0, H)
    x, r = 1.02, 0.19
    # the pole hides the strands behind it
    turns, y0, pitch = 3, 0.10, 0.66
    f = np.linspace(0, 1, 400)
    ph = 2 * math.pi * turns * f
    p = np.stack([x - r * np.cos(ph), y0 + pitch * turns * f], 1)
    seen = (np.sin(ph) > 0) | (np.abs(p[:, 0] - x) > 0.105)      # in front x grows while the shoot rises: a right-handed screw

    def runs():
        k = 0
        while k < len(f) - 1:
            if seen[k]:
                j = k
                while j < len(f) - 1 and seen[j]:
                    j += 1
                yield p[k:j + 1]
                k = j
            else:
                k += 1
    c.rounded_rect(x - 0.10, 0.02, x + 0.10, 2.72, 0.02, fill="white", color="ink", width=0.9)
    for q in runs():
        c.path(q, color="ink", width=5.4)
        c.path(q, color=STEM, width=3.8)
    e = p[-1]
    free = sh.spline([e, (e[0] + 0.02, e[1] + 0.20), (e[0] + 0.24, e[1] + 0.44), (e[0] + 0.62, e[1] + 0.50), (e[0] + 0.92, e[1] + 0.42)], 12)
    c.path(free, color="ink", width=4.6)
    c.path(free, color=STEM, width=3.0)
    for m in (24, -30):
        blade(c, free[-1], -15 + m, 0.20, 0.08, veins=0, width=0.6, fill="plastid")
    ce = (x, free[-1][1])
    a = np.radians(np.linspace(-14, 318, 90))
    el = np.stack([ce[0] + 0.96 * np.cos(a), ce[1] + 0.30 * np.sin(a)], 1)
    c.path(el, color="muted", width=1.0, dash="dashed")
    c.arrow(el[-2], el[-1] + (el[-1] - el[-2]) * 2.0, color="muted", width=1.3)
    three(c, (x - r, y0 + pitch), 172, 0.72)
    three(c, (x + r, y0 + pitch * 1.5), 8, 0.72)
    three(c, (x - r, y0 + pitch * 2), 166, 0.66)
    # the tendril
    s = 3.02
    rod(c, [(s + 0.04, 0.05), (s - 0.03, 1.0), (s + 0.02, 1.9), (s - 0.02, 3.18)], 0.13, spline=True)
    cucumber_leaf(c, (s - 0.05, 1.32), 206, 0.62)
    cucumber_leaf(c, (s + 0.06, 2.38), 24, 0.62)
    wire = 4.98
    c.path([(wire, 0.10), (wire, 2.05)], color="ink", width=2.2)
    y = 1.20
    n = 6
    p1 = coil(c, (s + 0.27, y), (s + 0.93, y), 0.10, n, hand=1, width=1.7)
    p2 = coil(c, (s + 1.13, y), (s + 1.79, y), 0.10, n, hand=-1, width=1.7)
    c.path([p1[-1], p2[0]], color="plastid", width=1.8)
    line(c, p2[-1], (wire - 0.06, y - 0.12), (wire + 0.07, y - 0.10), (wire + 0.09, y + 0.02), (wire + 0.0, y + 0.07), (wire - 0.07, y + 0.05), color="plastid", width=1.8)
    line(c, (s + 0.05, y + 0.04), (s + 0.16, y + 0.03), p1[0], color="plastid", width=1.8)
    say(c, 4.05, 0.62, "straight piece")
    lead(c, (4.05, 0.76), (s + 1.03, y - 0.13))
    say(c, 4.62, 2.24, "wire")
    lead(c, (4.76, 2.18), (wire - 0.02, 1.98))
    _ = bent
