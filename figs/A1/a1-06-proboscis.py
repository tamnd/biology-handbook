"""A1, Chapter 6, fig:a1-06-proboscis (05-flat-guests-and-long-hunters.md). The proboscis of a ribbon worm at rest, shot out and pulled back,
and a cut across the body. The colours are those of _layers.py, so the figure has no accent."""

import numpy as np

from _a1_06 import GREY, lead, oval, say, w
from _layers import INNER, OUTER, hollow, inner, middle, outer
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.55
TUBE = 0.060


def tube(c, pts, wide=TUBE):
    """The proboscis: a pale tube with dark walls."""
    c.polygon(sh.tube(sh.spline(np.array(pts, float), 8), wide), fill=OUTER, color="ink", width=0.7)


def prey(c, x, y, s=1.0, angle=0.0):
    t = np.linspace(0, 1, 30)
    p = sh.place(np.stack([(t - 0.5) * 0.62, 0.035 * np.sin(6 * t)], axis=1), (x, y), angle, s)
    nr = sh.normals(p)
    for k in range(3, 28, 3):
        c.segment(p[k] + nr[k] * 0.075 * s, p[k] - nr[k] * 0.075 * s, color="ink", width=0.5)
    c.polygon(sh.tube(p, 0.075 * s), fill=GREY, color="ink", width=0.5)


def nose(x, y, high, end):
    """The outline of the front end: a round nose at x, straight sides, and a straight cut at `end`."""
    front = [(0.62, 1.0), (0.42, 0.97), (0.20, 0.84), (0.05, 0.52), (0.0, 0.10), (0.05, -0.42), (0.20, -0.80), (0.42, -0.96), (0.62, -1.0)]
    p = sh.spline([(x + u, y + v * high) for u, v in front], 8)
    return np.vstack([p, [(end, y - high), (end, y + high)]])


def body(c, x, y, sheath):
    """The front end of the worm from the side, with its nose at x and the rest to the right; gives the height of the sheath."""
    end = x + 1.90
    m = y + 0.11
    gut = np.array([(x + 0.30, y - 0.34), (x + 0.33, y - 0.22), (x + 0.50, y - 0.11), (end, y - 0.11), (end, y - 0.23), (x + 0.60, y - 0.23), (x + 0.48, y - 0.27), (x + 0.44, y - 0.34)])
    room = np.array([(x - 0.01, m - 0.05), (x + 0.10, m - 0.035), (x + 0.22, m - 0.04), (x + 0.32, m - sheath), (x + 1.70, m - sheath), (x + 1.77, m), (x + 1.70, m + sheath), (x + 0.32, m + sheath),
                     (x + 0.22, m + 0.04), (x + 0.10, m + 0.035), (x + 0.02, m + 0.05)])
    outer(c, nose(x, y, 0.34, end), width=0.8)
    middle(c, nose(x + 0.055, y, 0.285, end), holes=[gut, room], step=0.10)
    c.polygon(gut, fill=INNER, color="ink", width=0.6)
    c.segment((x + 0.312, y - 0.345), (x + 0.428, y - 0.345), color="white", width=1.8)
    c.polygon(room, fill="white", color="ink", width=0.7)
    c.segment((x + 0.004, m - 0.04), (x + 0.018, m + 0.04), color="white", width=2.4)
    return m


def muscle(c, x0, x1, y):
    for d in (-0.022, 0.0, 0.022):
        c.segment((x0, y + d * 0.6), (x1, y + d), color="series2", width=1.1)


@figure("a1-06-proboscis", size=(W, H), aspect="equal",
        alt="Four panels, three side views of the front end of a ribbon worm and one cut across. Panel a, at rest: a long thin tube lies folded in a white sheath above the "
            "green gut, with a muscle at its rear end. Panel b, out: the sheath is narrower, and the tube sticks out at the front and is coiled round a small worm. "
            "Panel c, back: the muscle has shortened, the tube is in the sheath again, and the prey is at the mouth. Panel d, cut across: outer layer, middle layer with "
            "dots, a white sheath with the proboscis in it, the gut below, and a small white vessel on each side of the gut.")
def proboscis(c):
    c.view(0, W, 0, H)
    x = 0.72
    # (a) at rest
    y = 2.62
    say(c, 0.02, H - 0.12, "(a)~at rest", pos="right")
    m = body(c, x, y, 0.115)
    muscle(c, x + 1.42, x + 1.73, m)
    tube(c, [(x + 0.16, m), (x + 0.30, m + 0.0), (x + 0.42, m + 0.045), (x + 0.56, m - 0.05), (x + 0.70, m + 0.05), (x + 0.84, m - 0.05), (x + 0.98, m + 0.05), (x + 1.12, m - 0.05), (x + 1.26, m + 0.045), (x + 1.42, m)])
    lead(c, (x + 0.70, m + 0.05), (x + 0.62, 3.14))
    say(c, x + 0.50, 3.22, "proboscis")
    lead(c, (x + 1.58, m + 0.01), (x + 1.50, 3.14))
    say(c, x + 1.56, 3.22, "muscle")
    lead(c, (x + 0.36, y - 0.30), (x + 0.30, 2.11))
    say(c, x + 0.24, 2.02, "mouth")
    lead(c, (x + 1.02, y - 0.17), (x + 0.92, 2.11))
    say(c, x + 0.92, 2.02, "gut")
    lead(c, (x + 1.27, m - 0.08), (x + 1.50, 2.11))
    say(c, x + 1.54, 2.02, "sheath")
    # (b) out
    x2 = 3.42
    say(c, 2.72, H - 0.12, "(b)~out", pos="right")
    m = body(c, x2, y, 0.062)
    muscle(c, x2 + 0.55, x2 + 1.73, m)
    px, py = x2 - 0.40, y - 0.16
    prey(c, px, py, 1.15, angle=62)
    tube(c, [(x2 + 0.55, m), (x2 + 0.25, m), (x2 + 0.0, m - 0.01), (x2 - 0.16, m + 0.03), (x2 - 0.34, m + 0.02), (px - 0.10, py + 0.17), (px + 0.02, py + 0.07), (px + 0.14, py + 0.04), (px + 0.10, py - 0.04),
             (px - 0.10, py - 0.04), (px - 0.17, py - 0.11), (px - 0.02, py - 0.15), (px + 0.07, py - 0.17)], 0.055)
    lead(c, (px - 0.13, py - 0.27), (px + 0.02, 2.11))
    say(c, px + 0.06, 2.02, "prey")
    # (c) back
    y = 0.86
    say(c, 0.02, 1.60, "(c)~back", pos="right")
    m = body(c, x, y, 0.115)
    muscle(c, x + 1.42, x + 1.73, m)
    tube(c, [(x + 0.16, m), (x + 0.30, m + 0.0), (x + 0.42, m + 0.045), (x + 0.56, m - 0.05), (x + 0.70, m + 0.05), (x + 0.84, m - 0.05), (x + 0.98, m + 0.05), (x + 1.12, m - 0.05), (x + 1.26, m + 0.045), (x + 1.42, m)])
    prey(c, x + 0.10, y - 0.49, 1.15, angle=38)
    lead(c, (x + 0.14, y - 0.49), (x + 0.42, 0.24))
    say(c, x + 0.44, 0.22, "prey", pos="right")
    # (d) cut across
    x, y = 3.78, 0.86
    say(c, 2.72, 1.60, "(d)~cut across", pos="right")
    outer(c, oval(x, y, 0.66, 0.60, n=72))
    mid = oval(x, y, 0.61, 0.55, n=72)
    sheath = oval(x, y + 0.20, 0.235, 0.215, n=48)
    g = oval(x, y - 0.25, 0.25, 0.155, n=48)
    veins = [oval(x + s * 0.40, y - 0.21, 0.058, n=30) for s in (1, -1)]
    middle(c, mid, holes=[sheath, g, *veins])
    hollow(c, sheath, width=0.8)
    c.polygon(oval(x, y + 0.20, 0.095, n=36), fill=OUTER, color="ink", width=0.7)
    c.circle((x, y + 0.20), 0.030, fill="white", color="ink", width=0.5, n=24)
    inner(c, g, oval(x, y - 0.25, 0.185, 0.095, n=48))
    for v in veins:
        hollow(c, v, width=0.8)
    xr = 4.55
    for (u, v), ly, words in (((0.07, 0.24), 1.32, "proboscis"), ((0.21, 0.14), 1.04, "sheath"), ((0.45, -0.21), 0.70, "vessel"), ((0.20, -0.31), 0.38, "gut")):
        lead(c, (x + u, y + v), (xr, ly))
        say(c, xr + 0.03, ly, words, pos="right")
