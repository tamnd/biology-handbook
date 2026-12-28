"""F12, Chapter 8, fig:f12-08-crepis-seeds (05-seeds-that-fall-at-home.md). Two kinds of seeds, and where they land in a street."""

import numpy as np

from _f12_08 import EARTH, GREY, LEAF, LEAF2, SLAB, SOIL, STEM, SUN, TOOTH, curve, flying_seed, heavy_seed, leaf, put, rect, say, stroke, tint, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.10
A1 = 2.42


@figure("f12-08-crepis-seeds", size=(W, H), aspect="equal",
        alt="Two panels. Panel a: a seed head cut through, with many small tufted seeds in the middle and a few larger brown seeds at the rim. Beside it stand one flying seed, 0.1 milligrams, "
            "and one heavy seed, 0.27 milligrams. Panel b: a plant in a square of soil between grey paving. Two heavy seeds lie in the soil under it. Three tufted seeds have come down on the paving.")
def crepis_seeds(c):
    c.view(0, W, 0, H)
    c.text((0.04, H - 0.14), "(a)~one head cut through", pos="right")
    c.text((A1 + 0.22, H - 0.14), "(b)~in the street", pos="right")
    # (a) the head
    x, y = 0.80, 1.02
    stroke(c, curve([(x, 0.10), (x + 0.01, 0.5), (x, y)], 15), STEM, 3.4)
    c.polygon(sh.spline([(x - 0.10, y - 0.14), (x + 0.10, y - 0.14), (x + 0.42, y + 0.10), (x + 0.36, y + 0.16), (x, y + 0.12), (x - 0.36, y + 0.16), (x - 0.42, y + 0.10)], 5, closed=True), fill=LEAF, color="ink", width=1.0)
    for i in range(13):
        a = 150 - 10 * i
        r = np.radians(a)
        flying_seed(c, (x + 0.34 * np.cos(r), y + 0.13 + 0.20 * np.sin(r)), 0.52, a, 0.8)
    for m in (1, -1):
        for d, a in ((0.37, 30), (0.29, 45)):
            heavy_seed(c, (x + m * d, y + 0.20 + (0.05 if a > 40 else 0)), 0.22, 90 - m * (90 - a), 0.9)
        leaf(c, (x + m * 0.24, y - 0.02), 90 - m * 42, 0.34, LEAF2, width=0.8, flat=0.5)
    flying_seed(c, (1.98, 2.08), 0.62, 90)
    say(c, 1.98, 1.80, "0.1 mg")
    heavy_seed(c, (1.98, 1.32), 0.56, 12)
    say(c, 1.98, 1.05, "0.27 mg")
    # (b) the street in section
    X0, G = A1 + 0.22, 0.86
    s0, s1 = 3.10, 3.94
    rect(c, X0, 0.30, W, G, SOIL)
    for a, b in ((X0, s0), (s1, W)):
        rect(c, a, G - 0.18, b, G, SLAB, "ink", 0.9)
    px = 3.52
    for a, s in ((8, 0.36), (172, 0.36), (32, 0.32), (148, 0.32)):
        leaf(c, (px, G), a, s, LEAF, TOOTH, smooth=False)
    for dx, hh in ((-0.20, 0.80), (0.0, 1.02), (0.21, 0.86)):
        p = curve([(px, G), (px + 0.4 * dx, G + 0.5 * hh), (px + dx, G + hh)], 21)
        stroke(c, p, STEM, 1.8)
        for i in range(9):
            t = np.radians(20 + 17.5 * i)
            c.path([(px + dx, G + hh), (px + dx + 0.11 * np.cos(t), G + hh + 0.11 * np.sin(t))], color=GREY, width=0.8)
        c.polygon(sh.blob(0.045, 0.05, rough=0, n=12) + [px + dx, G + hh], fill=LEAF, color="ink", width=0.7)
    for dx, a in ((-0.29, 15), (0.29, -20)):
        heavy_seed(c, (px + dx, G - 0.13), 0.20, a, 0.8)
    for sx, sy, a in ((2.84, G + 0.08, 100), (4.42, G + 0.08, 75), (4.98, G + 0.08, 98)):
        flying_seed(c, (sx, sy), 0.30, a, 0.9)
    wind = curve([(3.84, 1.86), (4.25, 2.24), (4.68, 1.98), (4.93, 1.42)], 30)
    c.path([tuple(v) for v in wind], color="ink", width=1.0, dash="dashed", arrow="->")
    say(c, 4.42, 2.44, "the wind")
    say(c, px, 0.14, "soil")
    say(c, 4.60, 0.14, "asphalt")
