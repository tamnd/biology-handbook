"""C1, Chapter 7, fig:lab-setup (07-lab.md). The home DNA extraction in four steps: chop an onion into salty soapy
water in a warm water bath to break the cells; pour the mush through a strainer; layer cold spirit gently on top; lift
the white stringy clump from the boundary with a wooden stick. No flame. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, SKIN

CODE = "C1"
GLASS, LIQUID, SPIRIT = "muted", tint(SKIN, 0.78), tint("water", 0.82)


def glass(c, cx, floor, topw, botw, h, fill=None, level=0.0):
    """A tumbler centred on cx, its floor at y=floor, filled to `level` of its height."""
    tl, tr = cx - topw, cx + topw
    bl, br = cx - botw, cx + botw
    if fill and level > 0:
        f = min(level, 1.0)
        lw = botw + (topw - botw) * f
        c.polygon([(bl, floor), (br, floor), (cx + lw, floor + f * h), (cx - lw, floor + f * h)],
                  fill=fill, color=None)
    c.polyline([(tl, floor + h), (bl, floor), (br, floor), (tr, floor + h)], color=GLASS, width=1.4)


@figure("c1-07-lab-setup", size=(4.6, 2.5), panels=4,
        alt="Four steps of a home DNA extraction. A chopped onion in salty soapy water in a warm bath. The mush poured "
            "through a strainer into a second glass. Cold spirit layered gently on top. A wooden stick lifting a white "
            "stringy clump from the boundary between the layers.")
def lab_setup(a, b, d, e):
    # (a) chopped onion in salty soapy water, in a warm water bath.
    a.rounded_rect(-2.3, -1.9, 2.3, -0.4, 0.2, fill=tint("water", 0.7), color=GLASS, width=1.0)
    glass(a, 0, -1.6, 1.2, 0.7, 2.9, fill=LIQUID, level=0.7)
    for _ in range(9):
        rng = np.random.RandomState(_ * 5 + 1)
        a.point((rng.uniform(-0.8, 0.8), rng.uniform(-1.3, 0.1)), color=SKIN, r=2.2)
    a.text((0, -2.6), "salt, soap, warm", pos="below", size="footnotesize")

    # (b) the mush poured through a strainer into a second glass.
    b.polyline([(-1.3, 2.4), (1.3, 2.4), (0.5, 1.5), (-0.5, 1.5)], color=GLASS, width=1.4)
    for x in np.linspace(-0.45, 0.45, 5):
        b.segment((x, 1.5), (x, 1.35), color=GLASS, width=0.7)
    for y in (1.1, 0.7, 0.3):
        b.point((0, y), color=SKIN, r=2.0)
    glass(b, 0, -1.9, 1.1, 0.65, 2.4, fill=LIQUID, level=0.45)
    b.text((0, -2.6), "strain", pos="below", size="footnotesize")

    # (c) cold clear spirit poured gently down the tilted side, a layer on top.
    glass(d, 0, -1.9, 1.15, 0.7, 3.0, fill=LIQUID, level=0.5)
    glass(d, 0, -1.9, 1.15, 0.7, 3.0, fill=SPIRIT, level=0.0)
    d.polygon([(-0.86, -0.4), (0.86, -0.4), (1.0, 0.3), (-1.0, 0.3)], fill=SPIRIT, color=None)
    d.polyline([(2.0, 1.9), (1.3, 1.2), (1.1, 0.5)], color=GLASS, width=1.4)
    d.polyline([(2.4, 1.6), (1.7, 0.9)], color=GLASS, width=1.4)
    d.polyline([(1.2, 0.8), (0.7, 0.5), (0.3, 0.4)], color="water", width=1.2, arrow="->")
    d.text((0, -2.6), "cold spirit on top", pos="below", size="footnotesize")

    # (d) a wooden stick lifting a white stringy clump from the boundary.
    glass(e, 0, -1.9, 1.15, 0.7, 3.0, fill=LIQUID, level=0.45)
    e.polygon([(-0.82, -0.55), (0.82, -0.55), (0.98, 0.2), (-0.98, 0.2)], fill=SPIRIT, color=None)
    e.segment((0.5, 2.6), (-0.1, 0.0), color=SKIN, width=2.4)
    e.spline([(-0.1, 0.0), (0.2, 0.4), (-0.2, 0.8), (0.15, 1.2)], color=DNA, width=1.6)
    e.spline([(-0.1, 0.1), (-0.35, 0.5), (0.1, 0.9)], color=DNA, width=1.2)
    e.text((0, -2.6), "lift the threads", pos="below", size="footnotesize")
