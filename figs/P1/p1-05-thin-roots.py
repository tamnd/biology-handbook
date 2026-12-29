"""P1, Chapter 5, fig:p1-05-thin-roots (section 1). One volume of root as 1, 4 and 16 cylinders of the same length."""

import numpy as np

from _p1_05 import PALE, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
R = 0.22
Y0, Y1 = 1.18, 2.24
ENDS = 0.80


def cylinder(c, x, r):
    t = np.linspace(0, np.pi, 24)
    f = 0.28
    side = np.vstack([[(x - r, Y1)], np.stack([x - r * np.cos(t), Y0 - f * r * np.sin(t)], axis=1), [(x + r, Y1)]])
    c.polygon(side, fill=PALE, color="ink", width=0.7)
    t = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    c.polygon(np.stack([x + r * np.cos(t), Y1 + f * r * np.sin(t)], axis=1), fill="white", color="ink", width=0.7)
    c.circle((x, ENDS), r, fill=tint("series1", 0.72), color="ink", width=0.7)


@figure("p1-05-thin-roots", size=(W, H), aspect="equal",
        alt="Three groups of cylinders of one length, all with the same total volume. Left: one thick cylinder with radius r and surface S. Middle: four cylinders with half the "
            "radius and the surface 2S. Right: sixteen cylinders with a quarter of the radius and the surface 4S. Below each group its cut ends are drawn.")
def thin(c):
    c.view(0, W, 0, H)
    for x, n, r, gap, words, rad, surf in ((0.62, 1, R, 0.0, "1 root", "$r$", "$S$"), (1.98, 4, R / 2, 0.05, "4 roots", "$r/2$", "$2S$"), (4.10, 16, R / 4, 0.024, "16 roots", "$r/4$", "$4S$")):
        step = 2 * r + gap
        for k in range(n):
            cylinder(c, x + (k - (n - 1) / 2) * step, r)
        head(c, x, H - 0.14, words)
        say(c, x, 0.40, "radius " + rad)
        say(c, x, 0.16, "surface " + surf)
