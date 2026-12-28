"""A1, Chapter 11, fig:a1-11-wings-origin (section 4). Three ideas on the origin of the wing, each in a cut across a segment of the thorax."""

import numpy as np

from _a1_11 import FAINT, PALE, RED, closed, curve, line, oval, say, w
from _layers import dots
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
XS = [0.02, 1.80, 3.58]


def body(c, x, y):
    """The cut across a segment: a ring of skin with gut, heart and cord."""
    c.polygon(sh.blob(0.42, 0.40, rough=0, n=72, power=2.4) + np.array([x, y]), fill=PALE, color="ink", width=1.0)
    c.polygon(sh.blob(0.37, 0.35, rough=0, n=72, power=2.4) + np.array([x, y]), fill="white", color="ink", width=0.6)
    c.polygon(oval(x, y, 0.12), fill=FAINT, color="ink", width=0.7)
    c.polygon(oval(x, y + 0.25, 0.06, 0.045), fill=FAINT, color="ink", width=0.7)
    c.polygon(oval(x, y - 0.26, 0.09, 0.04), fill=FAINT, color="ink", width=0.7)


def limb(c, x, y, pieces, fill="white"):
    """A leg as a row of pieces: a list of points with a width at each point."""
    for (a, b, u, v) in pieces[::-1]:
        c.polygon(sh.tube(np.linspace((x + a[0], y + a[1]), (x + b[0], y + b[1]), 12), np.linspace(u, v, 12), taper=0.6), fill=fill, color="ink", width=0.9)


def flap(c, pts, fill=RED, **kw):
    p = sh.spline(pts, 8, closed=True)
    c.polygon(p, fill=fill, color="ink", width=1.0)
    return p


LEG = [((0.40, -0.24), (0.56, -0.36), 0.17, 0.14), ((0.58, -0.36), (0.82, -0.20), 0.13, 0.09), ((0.83, -0.22), (0.98, -0.66), 0.08, 0.05), ((0.98, -0.68), (1.10, -0.74), 0.05, 0.03)]


@figure("a1-11-wings-origin", size=(W, H), aspect="equal",
        alt="Three panels, each a cut across a middle segment with a leg on the right side. Panel a, from the back: the edge of the back grows out as a flat flap, "
            "shaded. Panel b, from the leg: the leg base has two more pieces and carries a small outgrowth, shaded; a dashed arrow shows it moving up with the leg "
            "base into the body wall. Panel c, from both: a flap of the back, shaded, and a piece of the leg base, shaded with dots, join into one wing.")
def origins(c):
    c.view(0, W, 0, H)
    y = 1.30
    for k, (x0, name, words) in enumerate(zip(XS, ("(a)", "(b)", "(c)"), ("from the back", "from the leg", "from both"), strict=True)):
        x = x0 + 0.46
        say(c, x0, H - 0.12, name, pos="right")
        say(c, x0 + 0.26, H - 0.12, words, pos="right")
        if k == 0:
            limb(c, x, y, LEG)
            body(c, x, y)
            flap(c, [(x + 0.26, y + 0.33), (x + 0.60, y + 0.46), (x + 1.02, y + 0.50), (x + 1.14, y + 0.44), (x + 1.00, y + 0.38), (x + 0.62, y + 0.33), (x + 0.38, y + 0.20)])
        if k == 1:
            limb(c, x, y, [((0.40, -0.14), (0.50, -0.18), 0.24, 0.22), ((0.54, -0.20), (0.62, -0.25), 0.20, 0.18), ((0.66, -0.28), (0.76, -0.34), 0.16, 0.13),
                           ((0.78, -0.34), (0.94, -0.22), 0.11, 0.08), ((0.95, -0.24), (1.06, -0.62), 0.07, 0.045), ((1.06, -0.64), (1.15, -0.69), 0.045, 0.03)])
            body(c, x, y)
            flap(c, [(x + 0.44, y - 0.06), (x + 0.56, y + 0.05), (x + 0.76, y + 0.09), (x + 0.82, y + 0.04), (x + 0.70, y - 0.02), (x + 0.56, y - 0.12)])
            c.spline(curve([(x + 0.86, y + 0.10), (x + 0.84, y + 0.34), (x + 0.66, y + 0.50), (x + 0.42, y + 0.44)], 30), color="ink", width=1.5, dash="dashed", arrow="->")
        if k == 2:
            limb(c, x, y, LEG)
            body(c, x, y)
            flap(c, [(x + 0.26, y + 0.33), (x + 0.60, y + 0.48), (x + 1.02, y + 0.52), (x + 1.14, y + 0.46), (x + 1.00, y + 0.40), (x + 0.66, y + 0.34), (x + 0.40, y + 0.24)])
            p = flap(c, closed((x + 0.40, y + 0.22), (x + 0.55, y + 0.285), (x + 0.68, y + 0.33), (x + 0.60, y + 0.14), (x + 0.52, y - 0.04), (x + 0.42, y - 0.06), n=3), fill="white")
            c.stipple(dots(p, step=0.055, margin=0.012, seed="both"), 0.022, color="accent", layer=2)
        if k == 0:
            say(c, x + 0.86, y + 0.70, "wing")
            say(c, x + 0.28, 0.44, "leg")
        if k == 1:
            say(c, x + 1.02, y + 0.62, "moves up")
            say(c, x + 0.20, 0.44, "leg base")
            c.path([(x + 0.30, 0.55), (x + 0.44, y - 0.28)], color="ink", width=0.6)
            c.path([(x + 0.34, 0.55), (x + 0.59, y - 0.36)], color="ink", width=0.6)
        if k == 2:
            say(c, x + 0.86, y + 0.70, "blade")
            say(c, x + 1.02, y + 0.10, "joint")
        if k == 0:
            c.path([(x + 0.36, 0.55), (x + 0.52, y - 0.42)], color="ink", width=0.6)
    say(c, W / 2, 0.12, "cuts across one segment; back above, belly below")
