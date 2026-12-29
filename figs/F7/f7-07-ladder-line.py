"""F7, Chapter 7, fig:f7-07-ladder-line. The line of the ladder, an unknown band with its interval, and the bend."""

import math

import numpy as np
from _f7_07 import CODE, LADDER, inch, lines, say, way  # noqa: F401
from bhb.figlib import BACK, figure, tint

READ = {10000: 13.5, 5000: 19.0, 3000: 25.0, 2000: 31.0, 1500: 36.0, 1000: 42.5, 500: 53.0}
FIT = [L for L in READ if L <= 3000]
_x = np.array([READ[L] for L in FIT])
_y = np.array([math.log10(L) for L in FIT])
SLOPE, START = np.polyfit(_x, _y, 1)
BAND, HALF = 32.0, 0.8


@figure(
    "f7-07-ladder-line",
    size=(5.3, 3.4),
    alt=(
        "A chart of the length in base pairs, on a scale with equal steps for equal factors, against the distance in "
        "millimetres. Seven points of a ladder fall from 10,000 at 13.5 millimetres to 500 at 53. A straight line runs through "
        "the five points from 3,000 to 500. The points at 5,000 and 10,000 lie far above its dashed continuation, where the grey "
        "curve bends up. A shaded strip at 32 millimetres leads to the line and to a narrow range of lengths around 1,920."
    ))
def line(c):
    inch(c)
    wide, high = 4.3, 2.6
    lo, hi = math.log10(300), math.log10(14000)

    def at(mm, pairs):
        return wide * mm / 62, high * (math.log10(pairs) - lo) / (hi - lo)

    def fit(mm):
        return 10 ** (START + SLOPE * mm)

    c.arrow((0, 0), (wide + 0.12, 0), width=0.7)
    c.arrow((0, 0), (0, high + 0.05), width=0.7)
    for mm in (0, 10, 20, 30, 40, 50, 60):
        c.tick(at(mm, 300), (0, 1))
        c.label(at(mm, 300), f"{mm}", pos="below", gap=3, size="footnotesize", tick=True)
    for pairs, name in ((500, "500"), (1000, "1,000"), (2000, "2,000"), (5000, "5,000"), (10000, "10,000")):
        c.tick(at(0, pairs), (1, 0))
        c.text((-0.05, at(0, pairs)[1]), name, pos="left")
    a, b = fit(BAND + HALF), fit(BAND - HALF)
    p, q = at(BAND - HALF, 300), at(BAND + HALF, 300)
    c.polygon([p, q, at(BAND + HALF, a), at(BAND - HALF, b)], fill=tint("accent", 0.72), color=None, layer=BACK)
    c.polygon([at(0, a), at(BAND + HALF, a), at(BAND - HALF, b), at(0, b)], fill=tint("accent", 0.72), color=None, layer=BACK)
    curve = [at(way(L), L) for L in np.geomspace(420, 13500, 60)]
    c.path(curve, color="muted", width=2.2, layer=BACK)
    c.segment(at(23.5, fit(23.5)), at(55, fit(55)), color="ink", width=1.1)
    c.segment(at(8, fit(8)), at(23.5, fit(23.5)), color="ink", width=0.9, dash="dashed")
    for L, mm in READ.items():
        c.point(at(mm, L), r=2.6)
    c.point(at(BAND, fit(BAND)), r=3.0, color="accent")
    say(c, at(BAND, 300)[0] + 0.1, 0.32, "unknown band", pos="right", color="accent")
    say(c, 0.1, at(0, 1640)[1], "1,820 to 2,020", pos="right", color="accent")
    lines(c, (at(19, 8000)[0], at(0, 8600)[1]), "here the|ladder bends", pos="right", align="left")
    say(c, at(46.5, 1000)[0], at(0, 1080)[1], "ladder", pos="right")
    say(c, 0.08, high + 0.12, "length (base pairs)", pos="right")
    say(c, wide / 2, -0.38, "distance (mm)")
