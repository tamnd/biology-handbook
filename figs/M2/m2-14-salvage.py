"""M2, Chapter 14, fig:m2-14-salvage. A new letter costs eight phosphate bonds, a saved one two."""

import numpy as np
from _m2_14 import card, inch, lines, tag
from bhb.figlib import figure, tint


def bonds(c, x, y, n):
    for k in range(n):
        c.circle((x + 0.17 * k, y), 0.062, n=24, fill=tint("energy", 0.65), color="energy", width=1.0)


@figure(
    "m2-14-salvage",
    size=(5.3, 3.0),
    alt=(
        "Above, a long road with twelve dots, one for each step, leads from small parts and PRPP to GMP, a letter. Under it stand"
        " eight discs for eight phosphate bonds. GMP falls apart into the base guanine and a sugar. From guanine a short arrow in"
        " colour, with the enzyme HPRT and PRPP, leads back to GMP in one step; next to it stand two discs. Another arrow leads"
        " from guanine to uric acid, which leaves the body."
    ))
def salvage(c):
    inch(c)
    card(c, 0.0, 2.0, 1.1, 2.55)
    lines(c, (0.55, 2.275), "small parts|and PRPP")
    card(c, 4.35, 2.0, 5.1, 2.55, color="ink", width=1.1)
    lines(c, (4.725, 2.275), "GMP|a letter")
    c.arrow((1.1, 2.275), (4.33, 2.275), width=1.4)
    for x in np.linspace(1.32, 4.06, 12):
        c.circle((x, 2.275), 0.045, n=20, fill="ink", width=0.4)
    c.text((2.7, 2.48), "twelve steps")
    bonds(c, 1.75, 1.98, 8)
    c.text((3.09, 1.98), "phosphate bonds", pos="right")
    card(c, 2.55, 0.35, 3.45, 0.9)
    lines(c, (3.0, 0.625), "guanine|a base")
    c.path([(4.95, 2.0), (4.95, 0.625), (3.47, 0.625)], color="muted", width=1.4, arrow="->")
    lines(c, (4.88, 0.38), "the letter falls apart", pos="left", align="right", color="muted")
    c.path([(3.0, 0.9), (3.0, 1.42), (4.55, 1.42), (4.55, 1.98)], color="accent", width=2.0, arrow="->")
    tag(c, (3.75, 1.42), "HPRT", 0.25)
    c.text((3.08, 1.12), "one step", pos="right", color="accent")
    c.path([(2.2, 1.42), (2.96, 1.42)], color="accent", width=1.4)
    c.text((2.14, 1.42), "PRPP", pos="left")
    bonds(c, 1.4, 1.17, 2)
    c.text((1.72, 1.17), "two bonds", pos="right")
    card(c, 0.35, 0.35, 1.25, 0.9)
    lines(c, (0.8, 0.625), "uric acid|leaves")
    c.arrow((2.53, 0.625), (1.29, 0.625), color="muted", width=1.4)
