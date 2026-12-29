"""P1, Chapter 8, fig:p1-08-summary (summary.md). The gases of a bean plant by day and by night, and the sugar of a year (waring1998)."""

from _p1_08 import SOIL, bean_plant, box, gas, head, moon, root, say, sun, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
Y0, G, TOP = 0.62, 1.32, 3.26                # the lower edge of the soil, the ground and the top of the sky
DAY, NIGHT = tint("water", 0.86), tint("ink", 0.74)
HALF = W / 2 - 0.05


@figure("p1-08-summary", size=(W, H), aspect="equal",
        alt="Two halves with the same bean plant. Left, day with a sun: a thick dashed arrow brings carbon dioxide to the leaves and one takes oxygen away. Thin dashed arrows "
            "show carbon dioxide that leaves the stem and the root. Right, night with a moon: only thin dashed arrows of carbon dioxide leave the leaves, the stem and the root. "
            "Below, a bar for sugar made by day is split into two parts: burnt, more than half in twelve forests, and kept.")
def summary(c):
    c.view(0, W, 0, H)
    for x0, sky, name in ((0.0, DAY, "day"), (W - HALF, NIGHT, "night")):
        box(c, x0, G, x0 + HALF, TOP, fill=sky, color=None)
        box(c, x0, Y0, x0 + HALF, G, fill=SOIL, color=None)
        c.segment((x0, G), (x0 + HALF, G), color="ink", width=1.0)
        head(c, x0 + HALF / 2, H - 0.11, name)
        x = x0 + 1.28
        root(c, x, G, 0.55, side=6, seed="sum")
        bean_plant(c, x, G, 1.35, leaves=4, size=0.34, pair=0.30, wide=0.72)
        gas(c, (x + 0.10, G + 0.16), (x + 0.60, G + 0.24), width=1.0)
        gas(c, (x + 0.10, G - 0.28), (x + 0.62, G - 0.36), width=1.0)
        say(c, x + 0.66, G - 0.36, r"CO\textsubscript{2}", pos="right")
    x = 1.28
    sun(c, 0.30, TOP - 0.32, 0.12, rays=10)
    gas(c, (0.16, G + 0.55), (0.66, G + 0.92), width=2.6)
    say(c, 0.24, G + 0.36, r"CO\textsubscript{2}")
    gas(c, (1.86, G + 1.12), (2.28, G + 1.46), width=2.6)
    say(c, 2.26, G + 1.68, r"O\textsubscript{2}")
    x = W - HALF + 1.28
    moon(c, W - HALF + 0.32, TOP - 0.32, 0.15, NIGHT)
    gas(c, (x - 0.58, G + 0.95), (x - 0.98, G + 1.16), width=1.0)
    gas(c, (x + 0.55, G + 1.12), (x + 0.95, G + 1.36), width=1.0)
    say(c, x + 0.98, G + 1.60, r"CO\textsubscript{2}")
    # the bar of the sugar
    say(c, 0.02, 0.26, "sugar made by day", pos="right")
    a, m, b = 1.62, 1.62 + 0.53 * (W - 1.64), W - 0.02
    box(c, a, 0.10, m, 0.42, fill=tint("rna", 0.60))
    box(c, m, 0.10, b, 0.42, fill=tint("plastid", 0.62))
    say(c, (a + m) / 2, 0.26, "burnt")
    say(c, (m + b) / 2, 0.26, "kept")
