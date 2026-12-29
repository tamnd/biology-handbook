"""A2, Chapter 3, fig:a2-03-skin-block (01-a-square-centimetre-of-skin.md). A block of skin with each layer at its true thickness.

Thickness: ICRP Publication 89 (ref icrp89): epidermis 70 micrometres; dermis from the mass of the skin of the reference man, 1.5 mm; horny layer
of clothed regions 7 to 15 micrometres, drawn as 15."""

import numpy as np
from _a2_03 import BLOOD, DERMIS, GREY, HORN, MELANIN, WATERP, coil, darker, fat, fibres, head, horny, lead, living, say, w, wave

from bhb.figlib import figure

W, H = w(1), 3.55
MM = 1 / 0.6          # inches on the page for one millimetre, left
UM = 1 / 60           # inches on the page for one micrometre, right
EPI, HORNY, DERM = 0.070, 0.015, 3180 / (1.1 * 19000) * 10
assert round(DERM, 1) == 1.5
assert abs(EPI * MM - 0.1167) < 1e-3


@figure("a2-03-skin-block", size=(W, H), aspect="equal",
        alt="A block of skin on the left and an enlarged part of it on the right. In the block a thin line at the top is the epidermis. Below it lies the dermis, about twenty times as thick, "
            "with wavy cords, thin red vessels, a hair in its root and the coil of a sweat gland with a duct to the surface. At the bottom are round fat cells. In the enlarged part the epidermis has "
            "tall cells with nuclei at the bottom, flatter cells above, and a horny layer of 15 flat sheets without nuclei on top.")
def block(c):
    c.view(0, W, 0, H)
    x0, x1, top = 1.02, 2.72, 3.20
    under = top - EPI * MM
    deep = under - DERM * MM
    low = 0.30

    c.polygon([(x0, deep - 0.08), (x1, deep - 0.08), (x1, under), (x0, under)], fill=DERMIS, color=None)
    fibres(c, x0 + 0.02, x1 - 0.02, deep + 0.03, under - 0.10, 150, 0.34)
    fat(c, x0, x1, low, deep, 0.085)
    # hair in its root
    c.polygon([(1.38, under), (1.50, deep - 0.10), (1.47, deep - 0.16), (1.38, deep - 0.18), (1.30, deep - 0.12), (1.22, under)][::-1], fill=HORN, color="membrane", width=0.6)
    c.path([(1.40, deep - 0.10), (1.30, under), (1.24, top + 0.28)], color=MELANIN, width=3.0)
    # vessels
    for y, a in ((deep + 0.16, 0.0), (under - 0.27, 0.5)):
        c.spline([(1.55, y), (1.85, y + 0.04), (2.2, y - 0.03), (2.5, y + 0.02), (x1, y)], color=BLOOD, width=1.8)
    c.spline([(1.68, deep + 0.18), (1.72, 1.4), (1.66, 2.2), (1.70, under - 0.26)], color=BLOOD, width=1.3)
    for x in np.arange(1.62, 2.70, 0.155):
        c.spline([(x, under - 0.27), (x + 0.015, under - 0.06), (x + 0.04, under - 0.035), (x + 0.065, under - 0.06), (x + 0.08, under - 0.27)], color=BLOOD, width=0.8)
    # sweat gland
    q = coil(2.28, deep + 0.36, 0.16, 0.13, turns=4)
    c.path(q, color=darker("#2493B8", 0.2), width=3.4)
    c.path(q, color=WATERP, width=2.0)
    duct = [tuple(q[-1]), (2.42, deep + 0.75), (2.36, 1.75), (2.42, 2.3), (2.38, under), (2.40, top)]
    c.spline(duct, color=darker("#2493B8", 0.2), width=2.6)
    c.spline(duct, color=WATERP, width=1.4)
    # epidermis
    xs = np.linspace(x0, x1, 200)
    bottom = wave(xs, under + 0.02, 0.05, 0.155, 0.02)
    c.polygon(np.vstack([np.stack([xs, bottom], axis=1), [(x1, top), (x0, top)]]), fill="#C9A07A", color="membrane", width=0.6)
    c.polygon([(x0, top - HORNY * MM), (x1, top - HORNY * MM), (x1, top), (x0, top)], fill="#7A5A14", color=None)
    c.path([(x0, low), (x1, low), (x1, top), (x0, top), (x0, low)], color="ink", width=0.8)

    # enlarged part
    a0, a1, t2 = 3.18, 4.42, 3.20
    base = t2 - EPI * 1000 * UM
    b2 = 0.92
    f = lambda x: wave(x, base + 0.10, 0.26, 0.86, 3.50)
    xs = np.linspace(a0, a1, 160)
    c.polygon(np.vstack([[(a0, b2), (a1, b2)], np.stack([xs, f(xs)], axis=1)[::-1]]), fill=DERMIS, color=None)
    fibres(c, a0 + 0.03, a1 - 0.03, b2 + 0.03, base - 0.22, 26, 0.5, seed=8, width=1.6)
    living(c, a0, a1, f, t2 - HORNY * 1000 * UM, 0.155, seed=3)
    horny(c, a0, a1, t2 - HORNY * 1000 * UM, t2, 15, 0.55)
    c.spline([(3.70, b2 + 0.02), (3.78, 1.55), (3.86, 1.90), (3.93, 1.97), (4.00, 1.90), (4.08, 1.55), (4.14, b2 + 0.02)], color=BLOOD, width=4.6)
    c.spline([(3.70, b2 + 0.02), (3.78, 1.55), (3.86, 1.90), (3.93, 1.97), (4.00, 1.90), (4.08, 1.55), (4.14, b2 + 0.02)], color="energy!35", width=2.8)
    c.path([(a0, b2), (a1, b2), (a1, t2), (a0, t2), (a0, b2)], color="ink", width=0.8)
    # where it was taken from
    k = UM * 1000 / MM
    bw, bh = (a1 - a0) / k, (t2 - b2) / k
    sx = 2.56
    c.path([(sx, top), (sx + bw, top), (sx + bw, top - bh), (sx, top - bh), (sx, top)], color="ink", width=0.9)
    c.path([(sx + bw, top), (a0, t2)], color=GREY, width=0.6)
    c.path([(sx + bw, top - bh), (a0, b2)], color=GREY, width=0.6)

    # labels, left
    for y, words, to in ((3.14, "epidermis", (x0, top - 0.05)), (2.25, "dermis", (x0, 2.25)), (0.44, "fat", (x0, 0.44))):
        say(c, 0.90, y, words, pos="left")
        lead(c, (0.92, y), to)
    say(c, 0.90, 1.55, "hair root", pos="left")
    lead(c, (0.92, 1.55), (1.31, 1.55))
    say(c, 2.94, 0.56, "sweat gland", pos="right")
    lead(c, (2.94, 0.56), (2.36, deep + 0.32))
    # labels, right
    for y, words, x in ((t2 - 0.13, "horny layer", a1), (2.45, "living cells", a1), (1.55, "vessel", 4.10), (1.10, "dermis", a1)):
        say(c, 4.54, y, words, pos="right")
        lead(c, (4.54, y), (x, y))
    # scale bars
    for x, long, words in ((1.50, 0.5 * MM, "0.5 mm"), (3.45, 40 * UM, "40 µm")):
        y = 0.18 if x < 2 else 0.78
        c.path([(x, y), (x + long, y)], color="ink", width=1.8)
        c.text((x + long + 0.05, y), words, pos="right")
    head(c, 3.80, 0.30, "10 times larger")
