"""F12, Chapter 5, fig:f12-05-opening-plate. A window seen from the side: outside a wall with a weed, inside a basil, a golden pothos and a can."""

import numpy as np
from _f12_05 import GREEN, HEART, LEAF, LEAF2, SKY, STEM, WALL, basil, curve, leaf, line, oval, pot, rect, stroke, sun, tint, w

from bhb.figlib import figure

W, H = w(1), 3.2
GLASS, SILL = 1.72, 0.98


@figure("f12-05-opening-plate", size=(W, H), aspect="equal",
        alt="A window from the side. Outside, at the left, a weed grows from a crack in an old wall under the sun. Inside, on a wide sill, stand a basil that leans to the glass and has one yellow leaf, a golden pothos with two hanging stems of heart-shaped leaves, and a watering can.")
def draw(c):
    c.view(0, W, 0, H)
    rect(c, 0, 0, GLASS, H, SKY)
    sun(c, 0.42, 2.72, 0.17, 12)
    # the garden wall, with a crack
    rs = np.random.RandomState(5)
    for k in range(5):
        y = 0.23 * k
        off = 0.0 if k % 2 else -0.2
        for j in range(4):
            x0, x1 = max(0.0, off + 0.42 * j), min(1.36, off + 0.42 * (j + 1))
            if x1 - x0 > 0.03:
                rect(c, x0, y, x1, y + 0.23, tint("#A08A72", 0.45 + 0.14 * rs.rand()), "white", 1.0)
    line(c, (0.78, 1.15), (0.74, 1.0), (0.82, 0.86), (0.77, 0.70), (0.84, 0.56), color="ink", width=1.8)
    # the weed: a rosette with one flower stalk, as in a dandelion
    for a, s in ((12, 0.44), (168, 0.46), (38, 0.42), (143, 0.40), (66, 0.34), (112, 0.36)):
        form = [(0, 0), (0.2, 0.04), (0.33, 0.12), (0.40, 0.06), (0.55, 0.16), (0.62, 0.08), (0.80, 0.18), (1.0, 0.0)]
        leaf(c, (0.78, 1.13), a, s, fill=LEAF if s > 0.41 else LEAF2, form=form, veins=0)
    line(c, (0.78, 1.15), (0.80, 1.55), (0.74, 1.86), color=STEM, width=1.8)
    for k in range(14):
        a = 2 * np.pi * k / 14
        line(c, (0.74, 1.90), (0.74 + 0.115 * np.cos(a), 1.90 + 0.10 * np.sin(a)), color="#E0AC25", width=2.6)
    c.polygon(oval(0.74, 1.90, 0.04), fill="#C98E16", color=None)
    # the house wall in section, the glass, the sill
    rect(c, GLASS - 0.10, 0, GLASS + 0.10, SILL - 0.10, WALL, "ink", 0.9)
    rect(c, GLASS - 0.10, H - 0.22, GLASS + 0.10, H, WALL, "ink", 0.9)
    rect(c, GLASS - 0.07, SILL - 0.10, GLASS + 0.07, SILL + 0.08, tint("#8A6A48", 0.35), "ink", 0.8)
    rect(c, GLASS - 0.07, H - 0.34, GLASS + 0.07, H - 0.22, tint("#8A6A48", 0.35), "ink", 0.8)
    rect(c, GLASS - 0.018, SILL + 0.08, GLASS + 0.018, H - 0.34, tint("#2493B8", 0.60), "ink", 0.5)
    rect(c, GLASS + 0.07, SILL - 0.10, W - 0.06, SILL, tint("#8A6A48", 0.50), "ink", 0.9)
    # basil
    r = pot(c, 2.52, SILL, top=0.66, base=0.46, high=0.58)
    basil(c, [(2.56, r - 0.02), (2.53, r + 0.42), (2.36, r + 0.85), (2.10, r + 1.16)], s=0.50, pairs=5, yellow=1, start=0.20)
    basil(c, [(2.64, r - 0.02), (2.72, r + 0.28), (2.70, r + 0.55), (2.60, r + 0.74)], s=0.34, pairs=3, start=0.42)
    # pothos: a few upright leaves, and two stems that hang over the sill
    r = pot(c, 3.66, SILL, top=0.60, base=0.42, high=0.46)
    for pts, ks in (([(3.60, r), (3.42, r + 0.16), (3.24, r - 0.10), (3.20, r - 0.60), (3.26, r - 1.05), (3.20, 0.20)], (22, 38, 53, 68, 83)),
                    ([(3.74, r), (3.96, r + 0.18), (4.12, r - 0.10), (4.13, r - 0.50), (4.06, 0.55)], (24, 42, 60, 80))):
        p = curve(pts, 101)
        stroke(c, p, color=STEM, width=1.8)
        for j, k in enumerate(ks):
            m = 1 if j % 2 else -1
            foot = p[k] + np.array([0.10 * m, 0.03])
            line(c, tuple(p[k]), tuple(foot), color=STEM, width=1.2)
            leaf(c, foot, -62 if m > 0 else -118, 0.29 - 0.014 * j, fill=LEAF if j % 2 else LEAF2, form=HEART, veins=1)
        leaf(c, p[100], -88, 0.17, fill=tint(GREEN, 0.65), form=HEART, veins=0)
    for a, s, x in ((128, 0.36, 3.58), (52, 0.38, 3.74), (92, 0.44, 3.66)):
        t = np.radians(a)
        foot = (x + 0.24 * np.cos(t), r + 0.26 * np.sin(t))
        line(c, (x, r - 0.02), foot, color=STEM, width=1.4)
        leaf(c, foot, a - 14 * np.sign(90.5 - a), s, fill=LEAF if a > 90 else LEAF2, form=HEART)
    # the can
    tin, dark = tint("#6E8798", 0.45), tint("#6E8798", 0.20)
    c.polygon([(4.52, SILL + 0.10), (4.36, SILL + 0.42), (4.27, SILL + 0.55), (4.33, SILL + 0.60), (4.45, SILL + 0.46), (4.62, SILL + 0.24)], fill=tin, color="ink", width=0.8)
    c.polygon([(4.18, SILL + 0.56), (4.33, SILL + 0.68), (4.36, SILL + 0.62), (4.24, SILL + 0.50)], fill=dark, color="ink", width=0.8)
    line(c, (4.95, SILL + 0.50), (5.14, SILL + 0.52), (5.17, SILL + 0.28), (4.98, SILL + 0.12), width=3.2, color="ink")
    line(c, (4.95, SILL + 0.50), (5.14, SILL + 0.52), (5.17, SILL + 0.28), (4.98, SILL + 0.12), width=1.9, color=dark)
    c.polygon([(4.52, SILL), (5.02, SILL), (4.98, SILL + 0.54), (4.56, SILL + 0.54)], fill=tin, color="ink", width=0.9)
    for y in (0.10, 0.44):
        c.path([(4.53, SILL + y), (5.01, SILL + y)], color="ink", width=0.5)
    c.polygon(oval(4.77, SILL + 0.54, 0.21, 0.035), fill=dark, color="ink", width=0.7)
