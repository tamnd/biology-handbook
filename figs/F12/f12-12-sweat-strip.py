"""F12, Chapter 12, fig:f12-12-sweat-strip (section 4). A drop of sweat leaves the skin, in four steps."""

import numpy as np

from _f12_12 import FAINT, PALE, RED, SHADE, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.55
PORE = -0.02                    # x of the opening of the gland


def surface(x):
    return 0.10 + 0.022 * np.sin(7.0 * np.asarray(x, float) + 1.6)


def base(c, vessel, filled):
    """A cut through the skin: two layers, a coiled gland with its duct, and a vessel that rises towards the surface."""
    c.view(-1.27, 1.27, -0.68, 0.68)
    x = np.linspace(-1.24, 1.24, 80)
    top = np.stack([x, surface(x)], axis=1)
    c.polygon(np.vstack([top, [(1.24, -0.66), (-1.24, -0.66)]]), fill=FAINT, color=None)
    under = np.stack([x, surface(x) - 0.13 + 0.018 * np.sin(17 * x)], axis=1)
    c.polygon(np.vstack([top, under[::-1]]), fill=PALE, color=None)
    c.path(under, color="muted", width=0.7)
    c.path(top, color="ink", width=1.5)
    # the vessel
    v = sh.spline([(1.19, -0.50), (0.90, -0.46), (0.66, -0.22), (0.44, -0.20), (0.34, -0.36), (0.12, -0.54), (-0.30, -0.56), (-1.19, -0.55)], 12)
    c.polygon(sh.tube(v, np.full(len(v), 0.13)), fill=vessel, color="ink", width=1.0)
    # the gland
    p = [(-0.10, -0.42)]
    for i in range(3):
        y = -0.42 + 0.095 * i
        a, b = (-0.24, -0.44) if i % 2 == 0 else (-0.44, -0.24)
        p += [(a, y), (b, y), (b + 0.055 * np.sign(b - a), y + 0.047)]
    p += [(-0.40, -0.135), (-0.20, -0.135), (-0.06, -0.11), (PORE + 0.02, -0.02), (PORE, 0.10)]
    c.spline(p, color="ink", width=5.4, cap="round")
    c.spline(p, color=RED if filled else "white", width=3.4, cap="round")


def bead(c, r, k=1.0):
    """A drop that sits on the skin above the opening."""
    y = float(surface(PORE))
    t = np.linspace(-0.08, np.pi + 0.08, 40)
    c.polygon(np.stack([PORE + r * np.cos(t), y + 0.95 * r * np.sin(t)], axis=1), fill=SHADE, color="ink", width=1.1 * k)
    c.spline([(PORE - 0.55 * r, y + 0.42 * r), (PORE - 0.36 * r, y + 0.64 * r), (PORE - 0.12 * r, y + 0.72 * r)], color="white", width=1.6)


def vapour(c, spots):
    for x, y in spots:
        c.circle((x, y), 0.022, fill="accent", color=None)


@figure("f12-12-sweat-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four drawings of skin with a coiled gland and a blood vessel. Panel a: arrows of heat rise from the vessel. Panel b: a drop sits above the opening of the gland. Panel c: dots fly up from the drop, "
            "and arrows run from the skin into it. Panel d: the drop is almost gone, grains of salt are left, and the vessel is pale.")
def strip(a, b, d, e):
    base(a, "accent", False)
    for x, y in ((0.36, -0.10), (0.56, -0.08), (0.78, -0.14)):
        a.arrow((x, y), (x + 0.02, 0.38), color="accent", width=1.8)
    a.caption = "blood brings heat to the skin"
    base(b, "accent", True)
    bead(b, 0.22)
    b.caption = "the gland presses out a drop"
    base(d, "accent", True)
    bead(d, 0.22)
    vapour(d, ((-0.16, 0.38), (0.02, 0.40), (0.17, 0.37), (-0.26, 0.47), (-0.07, 0.49), (0.11, 0.50), (0.28, 0.47), (-0.36, 0.58), (-0.17, 0.60), (0.03, 0.60), (0.22, 0.60), (0.40, 0.57)))
    for s in (-1, 1):
        d.arrow((PORE + s * 0.62, 0.02), (PORE + s * 0.20, 0.16), color="accent", width=1.8)
    d.arrow((0.40, -0.12), (0.13, 0.13), color="accent", width=1.8)
    d.caption = "water flies off and takes heat"
    base(e, SHADE, False)
    bead(e, 0.09, 0.8)
    vapour(e, ((-0.10, 0.42), (0.08, 0.52), (-0.02, 0.61)))
    for x in (-0.25, -0.17, 0.13, 0.20, 0.28):
        y = float(surface(x)) + 0.028
        e.polygon([(x - 0.022, y - 0.022), (x + 0.022, y - 0.022), (x + 0.022, y + 0.022), (x - 0.022, y + 0.022)], fill="white", color="ink", width=0.8)
    e.caption = "cooler blood, and salt is left"
