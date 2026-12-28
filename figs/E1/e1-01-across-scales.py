"""E1, Chapter 1, fig:e1-01-across-scales. The winter coat of the snowshoe hare from a gene to a population, on ground
with little snow. The weekly survival is that of Zimova, Mills and Nowak 2016 (0.96 for a hare that matches the ground,
0.89 at full contrast). The numbers of hares in the last column are made up. Our own drawing, not to scale."""

import math

from _e1_01 import BROWN, CODE, hare, w, words  # noqa: F401
from bhb.figlib import figure

X = [1.0, 3.15, 5.15, 7.3, 9.75]
ROWS = [(3.75, True, ["brown-winter", "allele"], "96 of 100"), (1.35, False, ["white-winter", "allele"], "89 of 100")]


@figure("e1-01-across-scales", size=(w(1), 2.95),
        alt="A chart with two rows and five columns headed gene, hair, coat, one week and population. The upper row"
            " starts with the brown-winter allele, whose switch is open, and leads to a hair full of pigment, a brown"
            " hare and 96 of 100 hares alive. The lower row starts with the white-winter allele, whose switch is"
            " filled, and leads to a hair with no pigment, a white hare and 89 of 100 alive. The last column shows"
            " eight hares, six brown and two white.")
def across_scales(c):
    c.view(-0.1, 10.9, 0.2, 5.75)
    for x, t in zip(X, ("gene", "hair", "coat", "one week", "population")):
        words(c, (x, 5.45), t)
    for y, brown, name, alive in ROWS:
        c.segment((0.1, y + 0.5), (1.9, y + 0.5), color="ink", width=1.4)
        c.polygon([(0.3, y + 0.32), (0.62, y + 0.32), (0.62, y + 0.68), (0.3, y + 0.68)], color="ink", width=0.9,
                  fill="white" if brown else "accent")
        c.polygon([(0.85, y + 0.32), (1.75, y + 0.32), (1.75, y + 0.68), (0.85, y + 0.68)], color="ink", width=0.9,
                  fill="light")
        words(c, (X[0], y - 0.15), name[0])
        words(c, (X[0], y - 0.65), name[1])
        hair = [(X[1] - 0.28, y - 0.6), (X[1] - 0.12, y + 0.1), (X[1] + 0.12, y + 0.65), (X[1] + 0.42, y + 1.05)]
        back = [(X[1] + 0.42, y + 1.05), (X[1] + 0.3, y + 0.55), (X[1] + 0.1, y - 0.05), (X[1] + 0.02, y - 0.6)]
        c.polygon(hair + back[1:], color="ink", width=0.9, fill="white")
        if brown:
            for k in range(7):
                t = k / 6
                px = X[1] - 0.12 + 0.42 * t + 0.03 * math.sin(3 * t)
                c.circle((px, y - 0.48 + 1.25 * t), 0.075 - 0.03 * t, color=None, fill="ink")
        hare(c, X[2] - 0.02, y + 0.1, s=0.62, brown=brown)
        c.text((X[3], y + 0.4), alive, pos="center")
        c.text((X[3], y - 0.1), "live on", pos="center")
        for x0, x1 in ((2.15, 2.6), (3.75, 4.2), (5.95, 6.4), (8.2, 8.65)):
            c.arrow((x0, y + 0.15), (x1, y + 0.15), color="ink", width=1.0)
    for k in range(8):
        hare(c, 9.27 + 1.0 * (k % 2), 4.15 - 1.05 * (k // 2), s=0.38, brown=k not in (2, 7))
