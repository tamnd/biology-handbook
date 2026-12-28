"""L5, Chapter 16, fig:l5-16-boots (05-what-your-boots-carry.md). A boot from one place to the next in four steps: look,
brush and wash, dry, go. Our own drawing, not to scale."""

import numpy as np

from _l5_16 import GREEN, SKIN, WOOD, boot, lines, tint, tuft, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.05
P = W / 4


def drop(c, x, y, s):
    c.polygon(sh.spline([(x, y + 1.3 * s), (x + 0.6 * s, y), (x, y - 0.6 * s), (x - 0.6 * s, y)], 6, closed=True), fill=tint("water", 0.3), color=None)


@figure("l5-16-boots", size=(W, H), aspect="equal",
        alt="Four drawings of a walking boot. 1, look: brown earth sticks to the boot and in the grooves of its sole, with three"
            " red seeds in it. 2, brush and wash: a brush lies at the sole, earth and red seeds fall, and drops of water"
            " run down. 3, dry: the clean boot stands with its sole up in the sun. 4, go: the clean, dry boot stands"
            " on the grass of the next place.")
def strip(c):
    c.view(0, W, 0, H)
    xs = [P * (k + 0.5) for k in range(4)]
    s = 0.84
    for k in range(1, 4):
        c.segment((P * k, 0.5), (P * k, H - 0.05), color="light", width=0.7)
    # 1
    boot(c, xs[0] - s / 2, 0.92, s, mud=1.0, seeds=True)
    # 2
    boot(c, xs[1] - s / 2 + 0.04, 1.08, s, mud=0.35, key="little")
    bx, by = xs[1] - 0.25, 0.90
    c.polygon([(bx, by), (bx + 0.44, by), (bx + 0.44, by - 0.075), (bx, by - 0.075)], fill=tint(WOOD, 0.45), color="ink", width=0.7)
    for j in range(12):
        a = bx + 0.02 + 0.036 * j
        c.segment((a, by), (a, by + 0.09), color="ink", width=0.7)
    rs = sh.rng("l5-16", "fall")
    for j in range(9):
        q = (xs[1] + rs.uniform(-0.5, 0.45), rs.uniform(0.58, 0.74))
        c.polygon(sh.blob(0.026, 0.02, rough=0.2, rs=rs, n=12) + q, fill=tint(WOOD, 0.05), color=None)
    for q in ((xs[1] - 0.36, 0.70), (xs[1] + 0.05, 0.62), (xs[1] + 0.34, 0.72)):
        c.polygon(sh.place(sh.blob(0.028, 0.017, rough=0, n=14), q, 30), fill="accent", color=None)
    for q in ((-0.44, 1.72), (-0.44, 1.45), (0.22, 1.78), (0.36, 1.62), (0.10, 1.90), (0.47, 1.42)):
        drop(c, xs[1] + q[0], q[1], 0.045)
    # 3: the sole up, in the sun
    class Up:                       # the same boot turned over
        def __init__(self, c, x, y):
            self.c, self.x, self.y = c, x, y

        def _t(self, pts):
            return np.asarray(pts, float) * (1, -1) + (0, 2 * self.y)

        def polygon(self, pts, **kw):
            self.c.polygon(self._t(pts), **kw)

        def path(self, pts, **kw):
            self.c.path(self._t(pts), **kw)
    boot(Up(c, 0, 0.985), xs[2] - s / 2 - 0.04, 0.46, s)
    sun = (xs[2] + 0.38, 1.83)
    c.circle(sun, 0.10, fill=tint("accent", 0.35), color=None, n=30)
    for t in np.radians(np.arange(0, 360, 45)):
        d = np.array([np.cos(t), np.sin(t)])
        c.segment(np.array(sun) + 0.13 * d, np.array(sun) + 0.18 * d, color="accent", width=1.0)
    # 4
    g = 0.86
    for j in range(7):
        tuft(c, xs[3] - 0.52 + 0.17 * j, g - 0.04, 0.24 if j in (0, 6) else 0.13, n=5, key=f"b{j}")
    boot(c, xs[3] - s / 2, 0.92, s)
    for k, words in enumerate((["1~~Look: earth", "and seeds"], ["2~~Brush", "and wash"], ["3~~Dry it", "right through"], ["4~~Now go to the", "next place"])):
        lines(c, xs[k], 0.37, words)
