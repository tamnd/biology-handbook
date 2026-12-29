"""F5, Chapter 13, fig:f5-13-palate-cut (07-turing-and-real-animals.md). The cut behind the second ridge of the palate of
a mouse embryo: before, what one idea expects, and what was seen. After the results of Economou and others (2012)."""

import numpy as np

from _f5_13 import CODE, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.55
RIDGE = "protein"
SKIN = "signal"
R1, R2, R3, CUT = 0.32, 0.67, 1.12, 0.78        # places of the ridges and of the cut from the left edge of a panel
WIDE = 1.5
Y0, Y1 = 0.72, 1.92


def half(x):
    """The half width of the palate at the place x from the front."""
    return 0.6 * np.sqrt(np.clip(1 - ((0.95 - np.clip(x, 0, 0.95)) / 0.95) ** 2, 0, 1)) ** 0.8


def palate(c, x0, first):
    mid = (Y0 + Y1) / 2
    x = first + (WIDE - first) * np.linspace(0, 1, 60) ** 2
    h = half(x)
    c.path([(x0 + a, mid + b) for a, b in zip(x, h, strict=True)] + [(x0 + a, mid - b) for a, b in zip(x[::-1], h[::-1], strict=True)],
           closed=True, fill=tint(SKIN, 0.86), color=None)
    for s in (1, -1):
        c.path([(x0 + a, mid + s * b) for a, b in zip(x, h, strict=True)], color="ink", width=0.9)
    if first > 0:
        gone = first * np.linspace(0, 1, 40) ** 2
        for s in (1, -1):
            c.path([(x0 + a, mid + s * b) for a, b in zip(gone, half(gone), strict=True)], color="muted", width=0.7, dash="dashed")
        c.segment((x0 + first, mid - half(first)), (x0 + first, mid + half(first)), color="ink", width=0.9)


def ridge(c, x0, x, name=None):
    mid = (Y0 + Y1) / 2
    t = np.linspace(-0.88, 0.88, 15)
    h = float(half(x))
    c.path([(x0 + x + 0.05 * k * k, mid + k * h) for k in t], color=RIDGE, width=3.4)
    if name:
        c.text((x0 + x + 0.03, mid + h + 0.11), name)


@figure("f5-13-palate-cut", size=(W, H), aspect="equal",
        alt="Three panels, each a piece of palate with dark ridges across it, the front of the mouth on the left. Panel a,"
            " before: ridges 1, 2 and 3, and a dashed line right behind ridge 2 shows the cut. Panel b, expected if a"
            " ridge only forbids: ridges 1 and 2 are gone, ridge 3 is as it was, and a new straight line stands along the"
            " cut. Panel c, seen: ridges 1 and 2 are gone, there is no line along the cut, and three branches grow from"
            " ridge 3 towards the cut.")
def palate_cut(c):
    c.view(0, W, 0, H)
    mid = (Y0 + Y1) / 2
    for k, name in enumerate(("(a)~before", "(b)~expected by one idea", "(c)~seen")):
        x0 = 0.1 + 1.77 * k
        c.text((x0 + 0.78, 2.4), name)
        palate(c, x0, 0.0 if k == 0 else CUT)
        ridge(c, x0, R3, "3")
        if k == 0:
            ridge(c, x0, R1, "1")
            ridge(c, x0, R2 - 0.03, "2")
            c.segment((x0 + CUT, 0.62), (x0 + CUT, 2.02), color="ink", width=1.0, dash="dashed")
            c.text((x0 + CUT, 0.52), "the cut")
            c.text((x0, 0.2), "front of the mouth", pos="right", color="mutedtext")
            c.arrow((x0 + 0.2, 0.32), (x0 + 0.02, 0.62), width=0.8, color="mutedtext")
        elif k == 1:
            h = float(half(CUT)) * 0.9
            c.segment((x0 + CUT + 0.07, mid - h), (x0 + CUT + 0.07, mid + h), color=RIDGE, width=3.4)
            lines(c, x0 + 0.95, 0.52, ["a new line", "along the cut"])
        else:
            for s in (-0.32, 0.0, 0.32):
                c.path([(x0 + R3 + 0.02, mid + s), (x0 + CUT + 0.12, mid + s * 1.05)], color=RIDGE, width=3.0)
            lines(c, x0 + 0.95, 0.52, ["branches grow", "from ridge 3"])
