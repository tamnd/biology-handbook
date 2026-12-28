"""F12, Chapter 5, fig:f12-05-willow. The two weighings of van Helmont: the shoot of 5 pounds and the tree of 169 pounds in the same tub.

The tree has 34 times the weight of the shoot, so it is drawn 3.2 times as tall (the cube root of 34). We know of no picture of the tree."""

import numpy as np
from _f12_05 import EARTH, LEAF, LEAF2, crumbs, curve, cut_pot, leaf, roots, say, stroke, tint, w

from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
BARK = tint("#7A6248", 0.25)
WILLOW = [(0, 0), (0.18, 0.07), (0.45, 0.10), (0.75, 0.06), (1.0, 0.0)]
FOOT, TOP = 0.36, 1.02


def tub(c, x, key):
    cut_pot(c, x, FOOT, 0.96, 0.78, TOP - FOOT, wall=0.06)
    for px, py, r in crumbs(x, FOOT + 0.06, 0.78, 0.94, TOP - FOOT - 0.10, key, r=(0.018, 0.034), gap=0.03, tries=2500):
        c.polygon(sh.blob(r, r, rough=0.1, rs=sh.rng("tub", key), n=10) + [px, py], fill=tint(EARTH, 0.40), color=None)


def twig(c, pts, n, size, thick, key, start=0.35, drop=0.0):
    """A twig with n narrow leaves in turn left and right."""
    p = curve(pts, 101)
    stroke(c, p, color=BARK, width=thick)
    for k in range(n):
        i = int(100 * (start + (0.96 - start) * k / max(n - 1, 1)))
        t = p[min(i + 3, 100)] - p[max(i - 3, 0)]
        a = np.degrees(np.arctan2(t[1], t[0]))
        m = 1 if k % 2 else -1
        leaf(c, p[i], a + m * (42 + drop), size, fill=LEAF if (k + key) % 3 else LEAF2, form=WILLOW, width=0.4, veins=0)
    leaf(c, p[100], np.degrees(np.arctan2(*(p[100] - p[95])[::-1])), size, fill=LEAF, form=WILLOW, width=0.4, veins=0)


@figure("f12-05-willow", size=(W, H), aspect="equal",
        alt="The same pot twice, cut open. Left, at the start: a willow shoot of 5 pounds in 200 pounds of soil. Right, after five years: a willow tree of 169 pounds, and soil that is 2 ounces lighter. An arrow between them says five years of water.")
def draw(c):
    c.view(0, W, 0, H)
    a, b = 0.78, 3.86
    tub(c, a, 1)
    tub(c, b, 2)
    roots(c, a, TOP - 0.22, 0.42, 0.30, 1, n=4, color=BARK, width=1.4, edge=None)
    roots(c, b, TOP - 0.08, 0.74, 0.50, 2, n=8, color=BARK, width=2.6, edge=None)
    # the shoot
    twig(c, [(a, TOP - 0.25), (a + 0.01, TOP + 0.2), (a - 0.02, TOP + 0.52)], 7, 0.20, 3.4, 0, start=0.55)
    twig(c, [(a, TOP + 0.12), (a + 0.12, TOP + 0.30), (a + 0.17, TOP + 0.50)], 4, 0.16, 1.8, 1, start=0.5)
    # the tree
    for k, (y0, pts, n) in enumerate((
            (0.55, [(-0.30, 0.80), (-0.62, 0.98), (-0.86, 0.92)], 12), (0.60, [(0.30, 0.86), (0.64, 1.02), (0.88, 0.94)], 12),
            (0.80, [(-0.24, 1.12), (-0.56, 1.42), (-0.82, 1.46)], 13), (0.86, [(0.26, 1.18), (0.56, 1.46), (0.84, 1.48)], 13),
            (1.10, [(-0.16, 1.46), (-0.36, 1.82), (-0.58, 1.96)], 12), (1.16, [(0.18, 1.50), (0.38, 1.84), (0.60, 1.96)], 12),
            (1.40, [(-0.06, 1.80), (-0.10, 2.08), (-0.20, 2.28)], 10), (1.40, [(0.08, 1.80), (0.14, 2.06), (0.22, 2.26)], 10))):
        twig(c, [(b, TOP + y0)] + [(b + x, TOP + y) for x, y in pts], n, 0.25, 2.6, k, start=0.30)
    t = np.linspace(0, 1, 40)
    trunk = np.stack([b + 0.02 * np.sin(3 * t), TOP - 0.12 + 1.70 * t], axis=1)
    c.polygon(sh.tube(trunk, 0.105 - 0.082 * t), fill=BARK, color=None)
    twig(c, [(b, TOP + 1.45), (b + 0.02, TOP + 1.9), (b, TOP + 2.25)], 10, 0.24, 2.6, 0, start=0.2)
    for x, y0, y1 in ((-0.02, 0.10, 0.42), (0.03, 0.32, 0.62), (0.0, 0.75, 1.0)):
        c.path([(b + x, TOP + y0), (b + x + 0.01, TOP + y1)], color=tint("#7A6248", 0.0), width=0.7)
    say(c, a + 0.36, TOP + 0.42, "5 pounds", pos="right")
    say(c, a, 0.14, "200 pounds of soil")
    say(c, b - 0.88, TOP + 2.10, "169 pounds", pos="left")
    say(c, b, 0.14, "2 ounces less soil")
    c.path([(1.66, 0.86), (2.96, 0.86)], color="#2493B8", width=3.0, arrow="->")
    say(c, 2.28, 0.62, "five years of water")
