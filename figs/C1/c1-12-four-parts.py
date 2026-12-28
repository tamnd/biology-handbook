"""C1, Chapter 12, fig:four-parts. The four parts of every cell signal, at one heart cell: the signal molecule, the
receptor, the relay and the response. The signal molecule stays outside in every panel. A drawing of our own, not to
scale."""

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_12 import RESPONSE, SIGNAL, dot, fibres, gate, patch, pocket, seven, wide7


CODE = "C1"

X = 0.0         # the receptor sits at x = 0; the membrane is on y = 0


@figure("c1-12-four-parts", size=(5.3, 2.4), alt="Four panels at one cell, left to right. Panel 1, a rust-red signal molecule approaches the skin from "
            "outside. Panel 2, it sits in a receptor that spans the skin, and the inner foot of the receptor has "
            "swung out, marked by a small arrow. Panel 3, a chain of three arrows carries the change down through the "
            "cytoplasm. Panel 4, the chain reaches a channel that opens and the heart cell contracts. The signal "
            "molecule stays outside in every panel.")
def four_parts(c):
    inches(c, 5.3, 2.4)
    wide, y0, y1, y = 1.06, 0.3, 2.0, 1.3
    names = ("signal molecule", "receptor", "relay", "response")
    for k, words in enumerate(names):
        a = 0.6 + 1.15 * k
        m = a + (0.53 if k < 3 else 0.33)
        holes = [(m - wide7(), m + wide7())] + ([(a + 0.62, a + 0.98)] if k == 3 else [])
        patch(c, a, a + wide, y0, y1, y, holes)
        seven(c, m, y, lit=k > 0)
        dot(c, (a + 0.3, 1.85) if k == 0 else pocket(m, y))
        c.text((a + 0.02, y1 + 0.02), str(k + 1), pos="above right", color="accent", gap=1)
        c.text((a + wide / 2, y0 - 0.04), words, pos="below", gap=1)
    a = 0.6
    c.arrow((a + 0.36, 1.79), (a + 0.48, 1.6), color=SIGNAL)
    a = 0.6 + 2 * 1.15
    way = [(a + 0.53, 0.98), (a + 0.4, 0.76), (a + 0.6, 0.6), (a + 0.46, 0.38)]
    for k in range(3):
        c.arrow(way[k], way[k + 1], color="ink", width=1.4)
        if k:
            c.circle(way[k], 0.04, fill=tint("ink", 0.6), color="ink", width=0.7)
    a = 0.6 + 3 * 1.15
    way = [(a + 0.36, 0.98), (a + 0.45, 0.82), (a + 0.63, 0.82), (a + 0.76, 1.05)]
    for k in range(3):
        c.arrow(way[k], way[k + 1], color="ink", width=1.4)
    gate(c, a + 0.8, y, half=0.13, gap=0.07)
    for v in (1.68, 1.5):
        c.circle((a + 0.8, v), 0.025, fill=RESPONSE, color=None)
    c.arrow((a + 0.8, 1.44), (a + 0.8, 1.1), color=RESPONSE)
    fibres(c, a + 0.53, 0.56, long=0.5)
    c.text((0.56, 1.75), "outside", pos="left", color="muted", gap=0)
    c.text((0.56, 0.75), "inside", pos="left", color="muted", gap=0)
