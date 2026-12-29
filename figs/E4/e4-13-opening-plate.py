"""E4, Chapter 13, fig:e4-13-opening-plate (index.md). A mammal on a plant-eating dinosaur, as a flow of ash caught them. Sizes and the places of hand, foot and
teeth after Han and others 2023; bodies and fur are restored, own outline."""

import numpy as np

from _e4_13 import CODE, FUR, SKIN, STONE, bar, curve, lead, limb, merge, oval, say, tint, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.95
G = 0.62


@figure("e4-13-opening-plate", size=(W, H), aspect="equal",
        alt="A plant-eating dinosaur with a beak lies on its belly, facing left. On its back sits a smaller mammal with dark fur, its teeth at the ribs and one hand at the lower jaw of the dinosaur. Specks of ash fall.")
def plate(c):
    c.view(0, W, 0, H)
    rs = np.random.RandomState(4)
    c.polygon([(0, 0.42), (W, 0.42), (W, G + 0.02), *[(x, G + 0.03 * np.sin(2.1 * x) + 0.02) for x in np.linspace(W, 0, 30)]], fill=STONE, color=None)
    # Psittacosaurus, facing left
    dark = tint("membrane", 0.35)
    skin = tint("membrane", 0.62)
    c.polygon(limb([(3.1, 0.95), (2.7, 0.78), (3.05, 0.7), (3.3, 0.66)], [0.4, 0.22, 0.12, 0.08]), fill=dark, color="ink", width=0.8)
    trunk = limb([(5.18, 0.72), (4.6, 0.7), (4.0, 0.78), (3.5, 0.92), (3.0, 1.03), (2.45, 1.04), (2.0, 1.0), (1.75, 1.0), (1.5, 1.05)], [0.02, 0.1, 0.24, 0.48, 0.72, 0.76, 0.56, 0.38, 0.36])
    head = curve([(1.72, 1.2), (1.5, 1.36), (1.25, 1.33), (1.05, 1.17), (0.96, 1.0), (0.99, 0.86), (1.08, 0.88), (1.2, 0.78), (1.45, 0.74), (1.62, 0.8), (1.75, 0.92)], closed=True)
    c.polygon(merge([trunk, head], 0.014), fill=skin, color="ink", width=1.0)
    # bristles of the tail
    for x in np.linspace(3.95, 4.75, 15):
        y0 = np.interp(x, [3.95, 4.6, 4.8], [0.9, 0.755, 0.745])
        c.spline([(x, y0), (x + 0.1, y0 + 0.16), (x + 0.24, y0 + 0.24)], color="ink", width=0.5)
    c.path(curve([(1.0, 0.92), (1.12, 0.93), (1.3, 0.9), (1.46, 0.95)]), color="ink", width=0.8)
    c.circle((1.31, 1.14), 0.04, fill="ink", color=None, n=20)
    c.circle((1.03, 1.06), 0.014, fill="ink", color=None, n=12)
    c.polygon([(1.52, 0.98), (1.68, 0.86), (1.56, 0.85)], fill=skin, color="ink", width=0.7)      # horn of the cheek
    c.polygon(limb([(2.1, 0.9), (1.92, 0.72), (1.66, 0.66), (1.54, 0.64)], [0.2, 0.12, 0.09, 0.07]), fill=skin, color="ink", width=0.8)
    thigh = merge([limb([(3.12, 1.0), (2.86, 0.86), (2.68, 0.8)], [0.52, 0.4, 0.2]), limb([(2.64, 0.82), (2.95, 0.72), (3.2, 0.68)], [0.17, 0.13, 0.1]), limb([(3.2, 0.68), (2.95, 0.63), (2.74, 0.62)], [0.09, 0.09, 0.07])], 0.012)
    c.polygon(thigh, fill=skin, color="ink", width=0.8)
    for k in range(4):
        x = 2.08 + 0.13 * k
        c.spline([(x, 1.22), (x + 0.03, 1.02), (x - 0.03, 0.84)], color="ink", width=0.5)
    # Repenomamus
    whole = lambda *a: merge([limb(*a)], 0.012)  # noqa: E731
    fur, deep = tint("accent", 0.38), tint("accent", 0.2)
    c.polygon(whole([(2.02, 1.66), (1.78, 1.42), (1.62, 1.12), (1.5, 0.86)], [0.2, 0.15, 0.1, 0.09]), fill=deep, color="ink", width=0.8)
    c.polygon(whole([(2.9, 1.58), (2.66, 1.3), (2.86, 1.0), (2.86, 0.77), (2.74, 0.72)], [0.36, 0.22, 0.12, 0.09, 0.07]), fill=deep, color="ink", width=0.8)
    body = limb([(3.12, 1.42), (2.9, 1.6), (2.55, 1.76), (2.2, 1.72), (2.0, 1.55), (1.98, 1.38)], [0.24, 0.44, 0.5, 0.46, 0.36, 0.28])
    tail = limb([(3.06, 1.46), (3.3, 1.38), (3.55, 1.42), (3.72, 1.5)], [0.17, 0.11, 0.07, 0.02])
    face = limb([(1.96, 1.5), (2.0, 1.32), (2.1, 1.18), (2.18, 1.08)], [0.3, 0.36, 0.26, 0.15])
    c.polygon(merge([body, tail, face], 0.012), fill=fur, color="ink", width=1.0)
    c.polygon(oval(1.86, 1.47, 0.075, 0.06, turn=60), fill=deep, color="ink", width=0.7)
    c.circle((2.05, 1.29), 0.024, fill="ink", color=None, n=16)
    c.path(curve([(2.2, 1.07), (2.12, 1.1), (2.04, 1.17)]), color="ink", width=0.8)
    for x, y in [(2.3, 1.85), (2.45, 1.8), (2.6, 1.87), (2.75, 1.76), (2.5, 1.68), (2.68, 1.64), (2.85, 1.66), (2.35, 1.7), (2.95, 1.54), (2.2, 1.65)]:
        c.spline([(x, y), (x + 0.05, y + 0.015), (x + 0.1, y - 0.005)], color="ink", width=0.5)
    c.polygon(whole([(2.95, 1.56), (2.72, 1.38), (2.92, 1.2), (3.0, 1.13)], [0.32, 0.24, 0.12, 0.09]), fill=fur, color="ink", width=0.8)
    # ash
    for _ in range(150):
        x, y = rs.uniform(0.05, W - 0.05), rs.uniform(0.72, H - 0.05)
        if (y > 2.2 and y < 2.62 and x < 2.4) or (1.7 < y < 2.08 and 3.1 < x < 5.2):
            continue
        c.circle((x, y), rs.uniform(0.007, 0.016), fill="muted", color=None, n=8)
    # labels
    for x, y, words, line in ((0.1, 2.4, "\\emph{Repenomamus}, about 47 cm", ((1.7, 2.28), (2.3, 1.95))), (3.3, 1.88, "\\emph{Psittacosaurus}, about 1.2 m", ((4.2, 1.76), (3.8, 0.94))),
                              (1.15, 0.24, "hand at the jaw", ((1.5, 0.36), (1.49, 0.8))), (2.3, 0.24, "teeth at the ribs", ((2.42, 0.36), (2.23, 1.05)))):
        say(c, x, y, words, pos="right")
        lead(c, *line)
    bar(c, 0.25, 0.26, 0.2 * 3.42, "20 cm")
