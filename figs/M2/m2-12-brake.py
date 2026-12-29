"""M2, Chapter 12, fig:m2-12-brake. Sterol in the membrane of the ER holds the messenger, and speeds the loss of the enzyme."""

import math

from _m2_12 import bilayer, inch, lines
from bhb.figlib import BACK, figure, tint

DX = 2.72


def sterol(c, x, y):
    c.path([(x - 0.035, y - 0.06), (x + 0.035, y - 0.06), (x + 0.035, y + 0.06), (x - 0.035, y + 0.06)], closed=True, fill="accent", color="accent",
           width=0.5, layer=6)


def enzyme(c, x, y, whole=True):
    kw = {"fill": tint("protein", 0.7), "color": "protein", "width": 1.0, "layer": 5}
    if whole:
        c.circle((x, y), 0.13, n=32, **kw)
    else:
        for dx, dy in ((-0.1, 0.04), (0.05, 0.1), (0.1, -0.05), (-0.03, -0.08)):
            c.circle((x + dx, y + dy), 0.04, n=16, **kw)


@figure(
    "m2-12-brake",
    size=(5.3, 3.45),
    alt=(
        "Two halves. Left, little sterol: a messenger protein with its escort leaves the membrane of the endoplasmic reticulum for"
        " the Golgi, is cut there, and its free part goes into the nucleus, where the gene for the reductase is read; many"
        " reductase discs stand on the membrane. Right, much sterol: small filled marks sit in the membrane, an anchor protein"
        " holds escort and messenger there, the gene is read little, and the reductase falls to pieces."
    ))
def brake(c):
    inch(c)
    for x, much in ((0, False), (DX, True)):
        c.text((x + 1.22, 3.12), "much sterol" if much else "little sterol")
        # the nucleus
        c.spline([(x + 0.62 + 0.6 * math.cos(math.pi * a / 6), 2.2 + 0.42 * math.sin(math.pi * a / 6)) for a in range(12)], closed=True, fill="#F6F3EE", color="muted", width=1.0, layer=BACK)
        c.text((x + 0.62, 2.75), "nucleus", color="muted")
        c.segment((x + 0.2, 2.05), (x + 1.04, 2.05), width=1.6)
        c.rounded_rect(x + 0.42, 1.98, x + 0.92, 2.12, 0.02, fill="white", color="ink", width=1.0, layer=3)
        if not much:
            c.circle((x + 0.32, 2.17), 0.075, n=24, fill="accent", color="accent", width=0.5, layer=4)
            c.path([(x + 0.42, 2.2), (x + 0.42, 2.34), (x + 0.72, 2.34)], arrow="->", color="accent", width=1.4)
        # the Golgi
        for k in range(3):
            c.spline([(x + 1.72, 2.36 - 0.13 * k), (x + 2.0, 2.43 - 0.13 * k), (x + 2.3, 2.36 - 0.13 * k)], color="#8A6D32", width=2.6)
        c.text((x + 2.0, 2.75), "Golgi", color="muted")
        # the membrane of the ER
        bilayer(c, x + 0.02, x + 2.46, 0.85, high=0.24, step=0.105)
        c.text((x + 0.0, 0.55), "membrane of the ER", pos="right", color="muted")
        # escort and messenger
        ex = x + 1.92
        c.rounded_rect(ex - 0.07, 0.69, ex + 0.07, 1.01, 0.04, fill=tint("ink", 0.7), color="ink", width=1.0, layer=5)
        c.circle((ex, 1.11), 0.075, n=24, fill="accent" if not much else tint("ink", 0.45), color="accent" if not much else "ink", width=0.5, layer=6)
        if much:
            c.rounded_rect(ex + 0.09, 0.65, ex + 0.27, 1.05, 0.04, fill="ink", color="ink", width=1.0, layer=5)
            lines(c, (ex + 0.02, 1.36), "held back")
            for sx in (0.13, 0.42, 1.2, 1.44, 1.68):
                sterol(c, x + sx, 0.85 + (0.06 if sx in (0.42, 1.44) else -0.06))
            enzyme(c, x + 0.8, 1.13, False)
            lines(c, (x + 0.75, 1.36), "reductase falls apart")
            c.text((x + 0.62, 1.65), "gene read little")
        else:
            c.path([(ex, 1.25), (ex, 1.98)], arrow="->", color="accent", width=1.6)
            c.path([(x + 1.66, 2.22), (x + 1.28, 2.2)], arrow="->", color="accent", width=1.6)
            for k in range(4):
                enzyme(c, x + 0.28 + 0.34 * k, 1.12)
            lines(c, (x + 0.75, 1.36), "much reductase")
            c.text((x + 0.62, 1.65), "gene read often")
    c.segment((2.59, 0.45), (2.59, 3.2), color="muted", width=0.6, dash="densely dashed")
