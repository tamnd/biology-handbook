"""A1, Chapter 6, fig:a1-06-planarian (01-a-worm-that-glides.md). The body plan of a planarian from above and cut across behind
the throat. The colours are those of _layers.py, so the figure has no accent."""

import numpy as np

from _a1_06 import flat_outline, lead, put, say, w
from _layers import INNER, inner, middle, outer, oval
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
S = 4.55


def half_width(outline, u):
    """The half width of the body at the abscissa u."""
    p = outline[outline[:, 1] >= 0]
    p = p[np.argsort(p[:, 0])]
    return float(np.interp(u, p[:, 0], p[:, 1]))


def gut(q, o):
    """Outlines of the gut: one branch to the front, two to the rear, with side pockets. Head to the right before q."""
    shapes = [sh.tube([(0.04, 0), (0.15, 0.0), (0.29, 0)], 0.026)]
    for u in np.linspace(0.075, 0.265, 7):
        r = half_width(o, u) - 0.030
        for m in (1, -1):
            shapes.append(sh.tube([(u, 0), (u + 0.006, m * r * 0.55), (u + 0.012, m * r)], [0.013, 0.012, 0.016]))
    for m in (1, -1):
        shapes.append(sh.tube(sh.spline([(0.04, 0), (0.022, m * 0.026), (-0.03, m * 0.036), (-0.20, m * 0.036), (-0.34, m * 0.028), (-0.445, m * 0.011)], 8), 0.020))
        for u in np.linspace(-0.40, 0.005, 13):
            y0 = np.interp(u, [-0.445, -0.34, -0.20, -0.03, 0.022], [0.011, 0.028, 0.036, 0.036, 0.030])
            r = half_width(o, u) - 0.026
            if r > y0 + 0.012:
                shapes.append(sh.tube([(u, m * y0), (u - 0.004, m * (y0 + r) / 2), (u - 0.008, m * r)], [0.012, 0.011, 0.014]))
    return [q(s) for s in shapes]


@figure("a1-06-planarian", size=(W, H), aspect="equal",
        alt="Two parts. Above, a planarian from above with its head to the left: a triangular head with two eyes, a brain like a horseshoe behind them, two long nerve "
            "cords, and a gut with one branch to the front and two to the rear, each with side pockets. A tube, the throat, lies in the middle. Below, a cut across the "
            "rear half: a flat oval with an outer layer that has short hairs on the underside, a middle layer that fills all the room, and two holes of the gut lined "
            "by the inner layer. The thickness is marked by an arrow.")
def planarian(c):
    c.view(0, W, 0, H)
    x, y = W / 2, 2.42
    q = put(x, y, S, flip=True)
    o = flat_outline(14)
    c.polygon(q(o), fill=tint("muted", 0.86), color="ink", width=0.9)
    for s in gut(q, o):
        c.polygon(s, fill=INNER, color=None)
    # the throat in its pocket, tied to the gut at its front end
    c.polygon(q(sh.tube([(0.025, 0), (-0.05, 0), (-0.13, 0)], 0.036)), fill="white", color="ink", width=0.8)
    c.segment(*q([(0.02, 0), (-0.135, 0)]), color="ink", width=0.6)
    for m in (1, -1):
        cord = [(0.345, m * 0.030), (0.27, m * 0.045), (0.05, m * 0.056), (-0.18, m * 0.052), (-0.36, m * 0.034), (-0.45, m * 0.012)]
        c.spline(q(cord), color="ink", width=1.5, cap="round")
    c.spline(q([(0.30, 0.040), (0.345, 0.036), (0.368, 0.016), (0.370, 0.0), (0.368, -0.016), (0.345, -0.036), (0.30, -0.040)]), color="ink", width=5.0, cap="round")
    for m in (1, -1):
        c.circle(q([(0.415, m * 0.030)])[0], 0.052, fill="white", color="ink", width=0.5, n=40)
        c.circle(q([(0.415, m * 0.024)])[0], 0.026, fill="ink", color=None, n=30)

    def at(u, v):
        return q([(u, v)])[0]

    top, low = 3.12, 1.70
    say(c, 0.02, 3.40, "(a)~from above", pos="right")
    for (u, v), lx, ly, words in (((0.415, 0.040), at(0.44, 0)[0], top - 0.06, "eye"), ((0.10, 0.060), at(0.07, 0)[0], top, "nerve cord"),
                                  ((-0.21, 0.040), at(-0.21, 0)[0], top, "branch of the gut")):
        lead(c, at(u, v), (lx, ly - 0.09))
        say(c, lx, ly, words)
    for (u, v), lx, ly, words in (((0.358, -0.030), at(0.355, 0)[0] - 0.12, low - 0.08, "brain"), ((-0.08, -0.010), at(-0.08, 0)[0], low + 0.03, "throat")):
        lead(c, at(u, v), (lx, ly + 0.09))
        say(c, lx, ly, words)
    # the cut
    say(c, 0.02, 1.36, "(b)~cut across", pos="right")
    x, y, a, b = W / 2, 0.76, 1.20, 0.27
    for u in np.linspace(-0.93, 0.93, 46):
        yy = y - b * (1 - abs(u) ** 2.6) ** (1 / 2.6)
        c.segment((x + a * u, yy + 0.02), (x + a * u - 0.02, yy - 0.055), color="ink", width=0.5)
    outer(c, oval(x, y, a, b, n=300, power=2.6))
    holes = [oval(x + m * 0.42, y, 0.27, 0.145) for m in (1, -1)]
    middle(c, oval(x, y, a - 0.055, b - 0.055, n=300, power=2.6), holes=holes)
    for m, h in zip((1, -1), holes, strict=True):
        inner(c, h, oval(x + m * 0.42, y, 0.205, 0.085))
        say(c, x + m * 0.42, y, "gut")
    xr = x + a + 0.12
    c.arrow((xr, y - b), (xr, y + b), width=0.9, both=True)
    say(c, xr + 0.07, y, "thickness", pos="right")
    lead(c, (x - 0.86, y + 0.215), (x - 0.98, 1.21))
    say(c, x - 0.98, 1.29, "outer layer")
    lead(c, (x + 0.0, y + 0.12), (x + 0.0, 1.21))
    say(c, x + 0.02, 1.29, "middle layer")
    lead(c, (x + 0.54, y + 0.11), (x + 0.92, 1.21))
    say(c, x + 1.02, 1.29, "inner layer")
    lead(c, (x - 0.4, y - b - 0.03), (x - 0.4, 0.27))
    say(c, x - 0.4, 0.18, "beating hairs")
