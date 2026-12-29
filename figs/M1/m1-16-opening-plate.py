"""M1, Chapter 16, fig:m1-16-opening-plate (index.md). A root with nodules and a drop of blood, with one globin chain of each (1GDJ and 2DN2)."""

import numpy as np

from _m1_16 import HAEM, atoms, chain, globin_turn, haem, inch, ribbon, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

W, H = w(1), 3.5
S = 0.0375
SOIL, ROOT, PINK, SKIN = tint("ink", 0.72), tint("ink", 0.90), tint("accent", 0.55), tint("accent", 0.86)
BLOOD = tint("accent", 0.10)


def glass(c, mark, centre, r, r0=0.05):
    """A circle that enlarges the marked place."""
    mark, centre = np.asarray(mark, float), np.asarray(centre, float)
    d = centre - mark
    a, b = np.arctan2(d[1], d[0]), np.arccos((r - r0) / np.hypot(*d))
    for m in (1, -1):
        u = np.array([np.cos(a + m * b), np.sin(a + m * b)])
        c.path([mark - r0 * u, centre - r * u], color="ink", width=0.7, layer=MAIN)
    c.circle(mark, r0, color="ink", width=0.8, layer=MAIN)
    c.circle(centre, r, fill="white", color="ink", width=1.0, layer=MAIN)


@figure("m1-16-opening-plate", size=(W, H), aspect="equal",
        alt="Two drawings side by side. On the left a root hangs down from the ground line with round nodules along it. One nodule is cut open and pink inside, and a "
            "line leads from it to a circle with a ribbon drawing of leghaemoglobin. On the right a drop of blood falls from a fingertip, and a line leads from it "
            "to a circle with a ribbon drawing of one beta chain of human haemoglobin. Both ribbons have the same helices in the same places round a dark haem.")
def plate(c):
    inch(c, W, H)
    mid = W / 2
    ground = 3.00
    c.polygon([(0, 0), (mid - 0.06, 0), (mid - 0.06, ground), (0, ground)], fill=SOIL, color=None)
    c.spline([(0, ground), (0.5, ground + 0.03), (1.1, ground - 0.02), (1.8, ground + 0.03), (mid - 0.06, ground)], color="ink", width=1.4)
    # stem and two leaves above the ground
    c.path([(0.62, ground), (0.62, H)], color="ink", width=6.0)
    c.path([(0.62, ground), (0.62, H)], color=tint("ink", 0.80), width=4.6)
    # the root and its branches
    main = [(0.62, ground), (0.60, 2.6), (0.66, 2.1), (0.58, 1.5), (0.64, 0.9), (0.60, 0.2)]
    side = [[(0.62, 2.62), (0.95, 2.50), (1.45, 2.56), (1.95, 2.44)], [(0.64, 2.30), (0.40, 2.12), (0.14, 2.05)], [(0.60, 1.62), (0.36, 1.40), (0.16, 1.05)],
            [(0.62, 0.75), (0.42, 0.50), (0.34, 0.12)]]
    for pts, wide in [(s, 2.6) for s in side] + [(main, 6.0)]:
        c.spline(pts, color="ink", width=wide + 1.2, cap="round")
    for pts, wide in [(s, 2.6) for s in side] + [(main, 6.0)]:
        c.spline(pts, color=ROOT, width=wide, cap="round")
    for x, y, r in ((0.44, 2.70, 0.10), (1.30, 2.66, 0.09), (1.72, 2.41, 0.10), (0.30, 2.20, 0.09), (0.76, 1.86, 0.11), (0.46, 1.30, 0.10), (0.26, 0.96, 0.08),
                    (0.82, 1.24, 0.10), (0.95, 0.50, 0.08), (0.30, 0.45, 0.08), (0.74, 2.44, 0.08)):
        c.circle((x, y), r, fill=ROOT, color="ink", width=0.9, layer=MAIN)
    # the nodule that is cut open
    cut = (1.02, 2.30)
    c.circle(cut, 0.17, fill=ROOT, color="ink", width=1.0, layer=MAIN)
    c.circle(cut, 0.125, fill=PINK, color=None, layer=MAIN)
    glass(c, cut, (1.60, 1.03), 0.95)
    # the finger from above and its drop
    finger = np.array([(3.02, H + 0.4), (3.00, 3.15), (3.02, 2.92), (3.12, 2.76), (3.26, 2.72), (3.40, 2.76), (3.50, 2.92), (3.52, 3.15), (3.50, H + 0.4)])
    c.spline(finger, fill=SKIN, color="ink", width=1.1)
    c.spline([(3.13, 3.22), (3.12, 3.02), (3.18, 2.90), (3.26, 2.87), (3.34, 2.90), (3.40, 3.02), (3.39, 3.22)], color="ink", width=0.7, layer=MAIN)
    drop = np.array([(3.26, 2.60), (3.21, 2.48), (3.155, 2.38), (3.15, 2.29), (3.20, 2.22), (3.26, 2.205), (3.32, 2.22), (3.37, 2.29), (3.365, 2.38), (3.31, 2.48)])
    c.spline(drop, closed=True, fill=BLOOD, color="ink", width=0.8, layer=MAIN)
    glass(c, (3.26, 2.33), (4.18, 1.03), 0.95, r0=0.04)
    turn = globin_turn()
    whale = chain("1MBN")["ca"].mean(0)
    for entry, name, near, x in (("1GDJ", "A", "HIS 97", 1.60), ("2DN2", "B", "HIS 92", 4.18)):
        ribbon(c, [(chain(entry, name), "accent", 0.36)], turn, (x, 1.03), S, centre=whale,
               small=[haem(entry, name, half=0.42), (*atoms(entry, near, name), HAEM, 0.28)], edge=0.35)
