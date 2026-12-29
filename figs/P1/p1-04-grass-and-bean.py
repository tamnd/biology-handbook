"""P1, Chapter 4, fig:p1-04-grass-and-bean (section 4). Where the growing places of a grass and of a bean lie, and what a cut at one height takes."""

import numpy as np

from _p1_04 import LEAF, SOIL, STEM, WOOD, YOUNG, blade, bud, lead, leafy, line, oval, rod, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.05
VW, VH = 2.60, 2.66
CUT = 1.30
G = 0.42


def ground(c):
    c.polygon([(0.0, 0.0), (VW, 0.0), (VW, G), (0.0, G)], fill=SOIL, color=None)
    c.path([(0.0, G), (VW, G)], color="ink", width=1.0)


def ribbon(c, pts, wide, young, flat):
    """A blade of grass from the ground up, dark at its base, with a straight cut end or a point."""
    p = sh.resample(sh.spline(pts, 12), n=60)
    t = np.linspace(0, 1, 60)
    v = np.full(60, wide) if flat else wide * np.clip((1 - t) / 0.55, 0.02, 1) ** 0.7
    nr = sh.normals(p)
    c.polygon(np.vstack([p + nr * v[:, None] / 2, (p - nr * v[:, None] / 2)[::-1]]), fill=LEAF, color="ink", width=0.8)
    k = int(np.searchsorted(p[:, 1], G + young))
    c.polygon(np.vstack([p[:k] + nr[:k] * v[:k, None] / 2, (p[:k] - nr[:k] * v[:k, None] / 2)[::-1]]), fill=YOUNG, color="ink", width=0.8)
    if flat:
        c.path([p[-1] + nr[-1] * wide / 2, p[-1] - nr[-1] * wide / 2], color=WOOD, width=2.4)


def grass(c, x, tops, flat=False):
    for k in range(7):
        a = -0.24 + 0.08 * k
        line(c, (x, G), (x + a * 0.7, G - 0.16), (x + a * 1.3, G - 0.36), width=0.8)
    for dx, bend, top in tops:
        ribbon(c, [(x + dx * 0.3, G), (x + dx, G + (top - G) * 0.5), (x + dx + bend, top)], 0.085, 0.20, flat)


def bean(c, x, cut):
    line(c, (x, G + 0.02), (x, 0.04), width=2.0)
    for m in (1, -1):
        line(c, (x, G - 0.08), (x + m * 0.16, G - 0.18), (x + m * 0.26, G - 0.34), width=0.9)
    top = CUT if cut else 2.10
    rod(c, [(x, G - 0.02), (x, 1.0), (x, top)], 0.095, fill=STEM)
    # the single opposite first leaves
    for m in (1, -1):
        blade(c, (x + m * 0.04, 0.98), 90 - m * 74, 0.40, 0.30, veins=2, stalk=0.13)
    if cut:
        c.polygon(oval(x, top + 0.045, 0.048, 0.02), fill=WOOD, color="ink", width=0.8)
        leafy(c, x + 0.04, 1.06, 0.62, 58, pairs=1)
        bud(c, x - 0.04, 1.03, 0.10, 130)
        return
    # one leaf of three leaflets
    e = np.array([x - 0.42, 1.74])
    c.path([(x, 1.58), e], color="ink", width=1.5)
    for a in (150, 78, 228):
        blade(c, e, a, 0.33, 0.23, veins=2)
    for m in (1, -1):
        bud(c, x + m * 0.04, 1.03, 0.10, 90 - m * 38)
    bud(c, x - 0.035, 1.63, 0.09, 112)
    leafy(c, x, 2.06, 0.38, 90, pairs=1)


@figure("p1-04-grass-and-bean", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a: a grass plant and a young bean plant side by side, with a dashed line across both at the height of the cut. The growing zones are marked in green. In "
            "the grass they lie at the base of the blades near the ground, below the line. In the bean the growing tip of the shoot lies at the top, above the line, "
            "and small buds lie in the angles of the leaves below it. Panel b: the same plants some days after the cut. The grass blades have straight cut ends, and "
            "they stand higher than the line. The bean stem ends in a dry stump at the line, and a new shoot grows from the angle of a leaf below it.")
def mown(a, b):
    for c in (a, b):
        c.view(0, VW, 0, VH)
        ground(c)
    grass(a, 0.52, [(-0.12, -0.24, 1.75), (0.12, 0.22, 1.85), (-0.04, -0.06, 2.12), (0.05, 0.10, 1.98)])
    bean(a, 1.92, False)
    say(a, 0.93, 0.70, "young", pos="right")
    lead(a, (0.92, 0.70), (0.58, 0.55))
    say(a, 1.53, 2.44, "tip", pos="left")
    lead(a, (1.54, 2.42), (1.87, 2.38))
    grass(b, 0.52, [(-0.14, -0.10, 1.52), (0.13, 0.10, 1.56), (-0.05, -0.03, 1.72), (0.05, 0.03, 1.66)], flat=True)
    bean(b, 1.92, True)
    for c in (a, b):
        c.path([(0.0, CUT), (VW, CUT)], color="ink", width=0.9, dash="dashed")
    a.caption = "before the cut"
    b.caption = "some days after the cut"
