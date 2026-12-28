"""F2, Chapter 4, fig:polar-cancel. A bond is lopsided when one atom pulls the shared electrons harder. Each lopsided
bond is a small arrow from the positive to the negative end. In water the two arrows add to a net pull, so water is
polar. In carbon dioxide the two arrows point opposite and cancel, so the molecule is not polar, although each bond
is lopsided."""

import math

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure

HALF = math.radians(104.5) / 2


@figure("f2-04-polar-cancel", size=(w(1), 2.5),
        alt="On the left, a bent water molecule: an oxygen marked O with a hydrogen on each side, and an arrow from"
            " each hydrogen toward the oxygen. The two arrows add to one upward arrow labelled net pull. Below,"
            " water, polar. On the right, a straight carbon dioxide molecule: a carbon between two oxygens, with an"
            " arrow from the carbon toward each oxygen, the two arrows pointing opposite ways. A label reads two"
            " pulls cancel. Below, carbon dioxide, not polar.")
def polar_cancel(c):
    # water, polar
    o = (0.0, 0.3)
    h1 = (o[0] - math.sin(HALF), o[1] - math.cos(HALF))
    h2 = (o[0] + math.sin(HALF), o[1] - math.cos(HALF))
    c.circle(o, 0.30, fill="energy", color="ink", width=1.0)
    c.text(o, r"\mathrm{O}", pos="center", color="white")
    for h in (h1, h2):
        c.circle(h, 0.20, fill="light", color="ink", width=1.0)
        c.text(h, r"\mathrm{H}", pos="center")
        # bond dipole arrow from H toward O
        v = (o[0] - h[0], o[1] - h[1])
        n = math.hypot(*v)
        c.arrow((h[0] + 0.22 * v[0] / n, h[1] + 0.22 * v[1] / n),
                (o[0] - 0.34 * v[0] / n, o[1] - 0.34 * v[1] / n), color="accent", width=0.9)
    c.arrow((o[0], o[1] + 0.36), (o[0], o[1] + 1.0), color="ink", width=1.4)
    c.text((0.0, 1.35), "net pull", pos="above")
    c.text((0.0, -0.75), "water: polar", pos="below")

    # carbon dioxide, not polar
    cx = 4.6
    cc = (cx, 0.0)
    o1 = (cx - 1.1, 0.0)
    o2 = (cx + 1.1, 0.0)
    c.circle(cc, 0.26, fill="ink", color="ink", width=1.0)
    c.text(cc, r"\mathrm{C}", pos="center", color="white")
    for oo in (o1, o2):
        c.circle(oo, 0.30, fill="energy", color="ink", width=1.0)
        c.text(oo, r"\mathrm{O}", pos="center", color="white")
        v = (oo[0] - cc[0], 0.0)
        n = abs(v[0])
        c.arrow((cc[0] + 0.3 * v[0] / n, 0.45), (oo[0] - 0.34 * v[0] / n, 0.45), color="accent", width=0.9)
    c.text((cx, 0.6), "two pulls cancel", pos="above")
    c.text((cx, -0.75), "carbon dioxide: not polar", pos="below")
