"""A1, Chapter 6, fig:a1-06-oxygen-sheet (02-how-thin-must-a-body-be.md). The oxygen in three sheets of tissue between two layers of
water, from the model of the chapter. The greatest thickness is h* = sqrt(8 D c / m) = 0.86 mm. A sheet of h < h* keeps the share
1 - (h/h*)^2 in the middle; a thicker sheet has oxygen to the depth h*/2 = 0.43 mm below each skin and none in its core."""

import numpy as np

from _a1_06 import PALE, WATER, hatch, say, w
from bhb.figlib import figure

PANELS = 3
W, H = w(1), 3.02
CW = W / PANELS
MM = 1.25                # inches for one millimetre
MID = 1.50
BEST = 0.86
HALF = 1.10              # half the height of a panel, water included


def share(z, h):
    """The oxygen at the height z over the middle of a sheet of the thickness h, as a share of that in the water."""
    d = h / 2 - np.abs(z)
    if h <= BEST:
        return 1 - (h / BEST) ** 2 * (1 - (2 * z / h) ** 2)
    return np.clip(1 - 2 * d / BEST, 0, None) ** 2


@figure("a1-06-oxygen-sheet", size=(W, H), aspect="equal",
        alt="Three panels side by side. Each shows a slab of tissue between two layers of water, and beside it a curve of the oxygen from the upper skin to the lower "
            "skin. Panel a, a sheet of 0.50 millimetres: the curve sinks to 66 per cent in the middle. Panel b, a sheet of 0.86 millimetres: the curve reaches zero at "
            "the middle. Panel c, a sheet of 1.40 millimetres: the curve reaches zero 0.43 millimetres below each skin, and a pale core of 0.54 millimetres lies between.")
def sheets(c):
    c.view(0, W, 0, H)
    for k, (h, tag) in enumerate(((0.50, "(a)~$h=0.50$ mm"), (0.86, "(b)~$h=0.86$ mm"), (1.40, "(c)~$h=1.40$ mm"))):
        x0 = CW * k + 0.03
        x1, x2, x3 = x0 + 0.72, x0 + 0.88, x0 + 1.50
        r = h / 2 * MM
        say(c, x0, H - 0.13, tag, pos="right")
        c.polygon([(x0, MID - HALF), (x3, MID - HALF), (x3, MID + HALF), (x0, MID + HALF)], fill=WATER, color=None)
        c.polygon([(x0, MID - r), (x1, MID - r), (x1, MID + r), (x0, MID + r)], fill=PALE, color=None)
        c.polygon([(x1, MID - r), (x3, MID - r), (x3, MID + r), (x1, MID + r)], fill="white", color=None)
        for m in (1, -1):
            c.segment((x0, MID + m * r), (x1, MID + m * r), color="ink", width=1.4)
            c.segment((x1, MID + m * r), (x3, MID + m * r), color="muted", width=0.5, dash="dashed")
        say(c, (x0 + x1) / 2, MID + (r + HALF) / 2, "water")
        say(c, (x0 + x1) / 2, MID - (r + HALF) / 2, "water")
        if h > BEST:
            e = (h - BEST) / 2 * MM
            c.polygon([(x0, MID - e), (x1, MID - e), (x1, MID + e), (x0, MID + e)], fill="white", color=None)
            hatch(c, x0, MID - e, x1, MID + e)
            c.polygon([(x0 + 0.13, MID - 0.10), (x1 - 0.13, MID - 0.10), (x1 - 0.13, MID + 0.10), (x0 + 0.13, MID + 0.10)], fill="white", color=None)
            say(c, (x0 + x1) / 2, MID, "core")
            for m in (1, -1):
                say(c, (x0 + x1) / 2, MID + m * (e + r) / 2, "tissue")
                c.segment((x0, MID + m * e), (x3, MID + m * e), color="muted", width=0.5, dash="dashed")
        else:
            say(c, (x0 + x1) / 2, MID, "tissue")
        # the curve
        for u, t in ((0.0, "0"), (1.0, "100\\,\\%")):
            xx = x2 + (x3 - x2) * u
            c.segment((xx, MID - HALF), (xx, MID + HALF), color="muted", width=0.5)
            c.segment((xx, MID - HALF), (xx, MID - HALF - 0.05), color="ink", width=0.7)
            c.text((xx - 0.05 * u, MID - HALF - 0.05), t, pos="below", size="footnotesize", tick=True)
        z = np.linspace(-h / 2, h / 2, 121)
        pts = np.stack([x2 + (x3 - x2) * share(z, h), MID + z * MM], axis=1)
        pts = np.vstack([[(x3, MID - HALF)], pts, [(x3, MID + HALF)]])
        c.path(pts, color="accent", width=1.8)
        if h < BEST:
            xm = x2 + (x3 - x2) * share(0.0, h)
            c.point((xm, MID), color="accent", r=2.0)
            c.text((xm - 0.03, MID), "66\\,\\%", pos="left", color="accent")
        say(c, (x2 + x3) / 2, 0.10, "oxygen")
