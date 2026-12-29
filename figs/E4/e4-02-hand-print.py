"""E4, Chapter 2, fig:e4-02-hand-print (05-the-hand-in-the-sandstone.md). The print of Chirotherium and a short trackway.
Our own outline after the descriptions and the pictures in diazmartinez2015 and bowden2010; the maker is restored after the
skeleton of Ticinosuchus and stands in dashed outline."""

from _e4_02 import GREY, LAST, SKIN, curve, manus, pes, put, say, w
from bhb.figlib import figure

W, H = w(1), 3.4


def maker(c, x, y, s):
    """A slim early relative of the crocodiles that walks on four upright legs."""
    q = lambda p: put(p, x, y, s)  # noqa: E731
    how = dict(fill=SKIN, color="ink", width=0.8, dash="dashed")
    for leg in ([(0.30, 0.27), (0.27, 0.16), (0.305, 0.08), (0.29, 0.015), (0.26, 0.0), (0.35, 0.0), (0.345, 0.09), (0.35, 0.17), (0.38, 0.27)], [(0.56, 0.29), (0.55, 0.17), (0.61, 0.09), (0.58, 0.02), (0.54, 0.0), (0.65, 0.0), (0.655, 0.1), (0.63, 0.18), (0.68, 0.29)]):
        c.polygon(q(curve(leg, n=5, closed=True)), **how)
    c.polygon(q(curve([(0.0, 0.40), (0.04, 0.44), (0.12, 0.475), (0.17, 0.46), (0.24, 0.42), (0.34, 0.41), (0.5, 0.42), (0.64, 0.41), (0.78, 0.33), (1.0, 0.22), (1.28, 0.13), (1.3, 0.115), (1.0, 0.165), (0.78, 0.235), (0.66, 0.25), (0.5, 0.265),
                       (0.36, 0.255), (0.26, 0.29), (0.18, 0.365), (0.1, 0.385), (0.02, 0.38)], closed=True)), **how)
    c.circle(q([(0.105, 0.445)])[0], 0.01 * s, fill="ink", color=None, n=14)


@figure("e4-02-hand-print", size=(W, H), aspect="equal",
        alt="On the left a right hind print: toes one to four point forward, and toe five, coloured "
            "and thick, bends outward like a thumb. A small front print lies ahead of it. In the "
            "middle a narrow trackway: the coloured toes point away from the middle line on both "
            "sides. On the right the maker in a dashed outline: a slim reptile with upright legs and "
            "a long tail.")
def hand(c):
    c.view(0, W, 0, H)
    x, y, s = 0.92, 0.55, 1.75
    pes(c, x, y, s, fill=GREY, outer=LAST)
    for n, (a, b) in {1: (-0.235, 0.80), 2: (-0.085, 1.045), 3: (0.09, 1.125), 4: (0.265, 1.0), 5: (0.47, 0.19)}.items():
        c.text((x + a * s, y + b * s), str(n), pos="center")
    c.path([(0.32, y + 0.1 * s), (0.32, y + 0.96 * s)], color="ink", width=0.8)
    for v in (0.1, 0.96):
        c.path([(0.27, y + v * s), (0.37, y + v * s)], color="ink", width=0.8)
    say(c, 0.02, 3.2, "a right hind foot", pos="right")
    say(c, 0.05, 0.3, "20~cm long", pos="right")
    say(c, 1.42, 0.62, ["toe five, on", "the outside"], pos="right")
    m = 3.02                                                       # the trackway
    c.path([(m, 1.02), (m, 3.3)], color="ink", width=0.8, dash="dashed")
    for k in range(4):
        side = 1 if k % 2 else -1
        yy = 1.05 + 0.58 * k
        pes(c, m + side * 0.13, yy, 0.42, -9 * side * 1.0, flip=side < 0, fill=GREY, outer=LAST, width=0.5, claws=False)
        if yy < 2.7:
            manus(c, m + side * 0.13, yy + 0.43, 0.17, -14 * side, flip=side < 0, width=0.4)
    say(c, m, 0.18, "a trackway from above")
    maker(c, 3.82, 1.5, 1.08)
    c.path([(3.75, 1.5), (5.25, 1.5)], color="muted", width=1.0)
    say(c, 4.52, 2.5, ["the maker,", "restored"])
    say(c, 4.5, 1.25, ["after a skeleton", "from Switzerland"])
