"""F7, Chapter 12, fig:f7-12-making-up. A normal fish, a fish with a blocked messenger and a fish with a broken gene."""

import numpy as np
from _f7_12 import CODE, SHADE, blob, card, cross, gene, inch, rod, say  # noqa: F401
from bhb.figlib import figure


PANELS = 3
W, H = 1.62, 2.32


def messenger(c, x, y, wide=0.62, whole=True):
    if whole:
        t = np.linspace(0, 1, 30)
        c.spline([(x - wide / 2 + wide * a, y + 0.03 * np.sin(12 * a)) for a in t], color="ink", width=1.8)
        return
    for a, b, lift in ((0, 0.2, 0.02), (0.3, 0.45, -0.05), (0.55, 0.75, 0.05), (0.85, 1, -0.03)):
        c.segment((x - wide / 2 + wide * a, y + lift), (x - wide / 2 + wide * b, y - lift), color="ink", width=1.8)


def proteins(c, x, y, n, color):
    for k in range(n):
        blob(c, x + 0.19 * (k - (n - 1) / 2), y, 0.08, color, seed=k, width=0.6)


@figure(
    "f7-12-making-up",
    size=(5.29, 3.1),
    alt=(
        "Three panels with a gene and its relative. Panel a: the gene gives a messenger and a protein, the "
        "relative gives little. Panel b: an orange clip sits on the messenger, there is no protein, and the "
        "relative gives little. Panel c: the gene has a fault, its messenger is in pieces, an arrow leads to the "
        "relative, and the relative gives much protein."
    ))
def making_up(c):
    inch(c)
    for k, title in enumerate(("(a)~normal", "(b)~blocked", "(c)~broken gene")):
        x = W / 2 + (W + 0.2) * k
        card(c, x - W / 2, -H / 2, x + W / 2, H / 2)
        c.text((x - W / 2, -H / 2 - 0.15), r"\strut " + title, pos="right", gap=0)
        say(c, x - 0.38, H / 2 - 0.17, "gene")
        say(c, x + 0.4, H / 2 - 0.17, "relative")
        y = H / 2 - 0.42
        rod(c, x - 0.76, x - 0.02, y)
        rod(c, x + 0.06, x + 0.76, y)
        gene(c, x - 0.6, x - 0.16, y)
        gene(c, x + 0.2, x + 0.62, y, fill=SHADE)
        if k == 2:
            c.rounded_rect(x - 0.42, y - 0.075, x - 0.34, y + 0.075, 0.002, fill="series2", color=None)
        for s, fat in ((-0.38, 1.2), (0.41, 1.2 if k < 2 else 2.8)):
            c.arrow((x + s, y - 0.14), (x + s, y - 0.4), color="muted", width=fat)
        low = y - 0.6
        messenger(c, x - 0.38, low, whole=k < 2)
        messenger(c, x + 0.41, low, 0.5)
        if k == 2:
            messenger(c, x + 0.41, low - 0.15, 0.5)
        if k == 1:
            c.rounded_rect(x - 0.48, low - 0.08, x - 0.28, low + 0.08, 0.03, fill="series2", color="ink", width=0.7)
        base = low - 0.72
        for s, on in ((-0.38, k == 0), (0.41, True)):
            if on:
                c.arrow((x + s, low - (0.14 if s < 0 or k < 2 else 0.28)), (x + s, base + 0.16), color="muted", width=1.2)
        if k == 0:
            proteins(c, x - 0.38, base, 3, "series1")
        else:
            cross(c, x - 0.38, base, 0.08)
        proteins(c, x + 0.41, base, 3 if k == 2 else 1, SHADE)
        say(c, x, base - 0.38, ("healthy", "ill", "hardly ill")[k])
        if k == 2:
            c.spline([(x - 0.3, low - 0.14), (x - 0.14, low - 0.36), (x + 0.02, low - 0.2), (x + 0.06, low + 0.1), (x + 0.1, y - 0.24)], color="series2", width=1.4)
            c.arrow((x + 0.09, y - 0.29), (x + 0.2, y - 0.14), color="series2", width=1.4)
