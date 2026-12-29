"""A2, Chapter 14, fig:a2-14-urine-scale (section 1). Eight shades of urine, and the osmolality of urine and plasma in two groups.

Means of 24 hours: shade 1.8 and 3.1, urine 371 and 767 mOsm/kg (ref perrier2013). Plasma 275 to 295 (ref statpearls2024), end of the scale 1,200 (ref openstaxurine). The shades are drawn by eye."""

import numpy as np
from _a2_14 import SHADES, box, say, w

from bhb.figlib import figure, tint

W, H = w(1), 3.30


@figure("a2-14-urine-scale", size=(W, H), aspect="equal",
        alt="Panel a: a row of eight tubes from almost clear to brown yellow, numbered 1 to 8, with two marks above it: drank much at shade 1.8 and drank little at shade 3.1. "
            "Panel b: a scale of osmolality from 0 to 1,200 milliosmoles for each kilogram. A narrow grey band at 275 to 295 is the plasma. A point at 371 belongs to people who drank much, and a point at 767 to people who drank little.")
def scale(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right", gap=0)
    say(c, 0.02, 1.20, "(b)", pos="right", gap=0)
    X = lambda k: 0.62 + 0.585 * (k - 1)
    top, bot, r = 2.56, 1.86, 0.17
    for k in range(1, 9):
        x = X(k)
        arc = [(x - r * np.cos(v), bot - r * np.sin(v)) for v in np.linspace(0, np.pi, 24)]
        c.polygon([(x - r, top - 0.16), *arc, (x + r, top - 0.16)], fill=SHADES[k - 1], color=None)
        c.path([(x - r - 0.03, top), (x - r, top - 0.02), *arc, (x + r, top - 0.02), (x + r + 0.03, top)], color="ink", width=1.1)
        c.path([(x - r, top - 0.16), (x + r, top - 0.16)], color="ink", width=0.6)
        say(c, x, bot - r - 0.13, str(k))
    for k, words, pos, dx in ((1.8, "drank much: 1.8", "center", -0.02), (3.1, "drank little: 3.1", "center", 0.28)):
        c.arrow((X(k), 2.88), (X(k), 2.62), color="ink", width=1.6)
        say(c, X(k) + dx, 3.02, words, pos=pos)
    # the axis
    x0, x1, y = 0.45, W - 0.30, 0.52
    at = lambda v: x0 + (x1 - x0) * v / 1200
    box(c, at(275), y - 0.10, at(295), y + 0.42, tint("ink", 0.62), None)
    c.path([(x0, y), (x1, y)], color="ink", width=1.2)
    for v in range(0, 1201, 200):
        c.path([(at(v), y), (at(v), y - 0.06)], color="ink", width=0.9)
        say(c, at(v), y - 0.18, "1,200" if v == 1200 else "1,000" if v == 1000 else str(v))
    say(c, (x0 + x1) / 2, 0.10, "osmolality (mOsm/kg)")
    say(c, at(285), y + 0.56, "plasma of both")
    for v, words, s, pos, dx in ((371, "urine, drank much", 1.8, "right", 0.10), (767, "urine, drank little", 3.1, "right", 0.10)):
        c.circle((at(v), y + 0.14), 0.075, fill=SHADES[round(s) - 1], color="ink", width=1.1)
        say(c, at(v) + dx, y + 0.24, words, pos=pos, gap=0)
