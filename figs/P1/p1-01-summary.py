"""P1, Chapter 1, fig:p1-01-summary (summary.md). What goes into a bean plant, what goes out and what stays."""

from _p1_01 import SOIL, bean_plant, box, gas, head, lead, root, say, sun, w, wet
from bhb.figlib import figure

W, H = w(1), 3.55
G = 1.12
X = 2.55


@figure("p1-01-summary", size=(W, H), aspect="equal",
        alt="A bean plant with leaves in light and roots in soil. A dashed arrow brings carbon dioxide, 44 grams, to a leaf. A thin arrow brings water, 18 grams, to the "
            "root. A dashed arrow takes oxygen, 32 grams, away from the leaf. Sugar units, 30 grams, stay in the plant. A small dotted arrow from the soil brings "
            "nitrogen and minerals, a few percent.")
def summary(c):
    c.view(0, W, 0, H)
    box(c, 0.02, 0.02, W - 0.02, G, fill=SOIL, color=None)
    c.segment((0.02, G), (W - 0.02, G), color="ink", width=1.2)
    sun(c, 0.42, H - 0.42, 0.17)
    say(c, 0.82, H - 0.31, "light: energy,", pos="right")
    say(c, 0.82, H - 0.53, "no mass", pos="right")
    root(c, X, G + 0.01, 0.92, side=12, wide=0.085, seed="sum", spread=0.62, fill="white")
    bean_plant(c, X, G, 1.72, leaves=4, size=0.44, pair=0.40, wide=0.95)
    gas(c, (1.02, 2.02), (1.62, 2.02))
    head(c, 0.10, 2.14, "44 g", pos="right")
    say(c, 0.10, 1.92, "carbon dioxide", pos="right")
    gas(c, (3.32, 2.52), (4.04, 2.68))
    head(c, 4.14, 2.76, "32 g", pos="right")
    say(c, 4.14, 2.54, "oxygen", pos="right")
    lead(c, (4.10, 1.66), (2.62, 1.38))
    head(c, 4.14, 1.78, "30 g", pos="right")
    say(c, 4.14, 1.56, "sugar units stay", pos="right")
    wet(c, (1.16, 0.62), (1.98, 0.62))
    head(c, 0.52, 0.74, "18 g", pos="right")
    say(c, 0.52, 0.52, "water", pos="right")
    c.segment((3.56, 0.62), (3.14, 0.62), color="membrane", width=1.2, dash="dotted")
    c.arrow((3.18, 0.62), (3.04, 0.62), color="membrane", width=1.2)
    say(c, 3.62, 0.74, "nitrogen, minerals:", pos="right")
    say(c, 3.62, 0.52, "a few percent", pos="right")
