"""L5, Chapter 4, fig:l5-04-ten-readings (06-how-sure-is-the-point.md). One place read ten times with a phone, in three steps.
Made-up numbers: metres east and north of the true place."""

import numpy as np

from _l5_04 import SKY, w
from bhb.figlib import figure, tint

READ = np.array([(3, 2), (5, -1), (2, 6), (7, 3), (-2, 1), (4, -4), (6, 5), (1, -2), (9, 1), (5, 9)], float)
W, H = w(1), 2.45
PER = 1.62 / 21.0


@figure("l5-04-ten-readings", size=(W, H), aspect="equal",
        alt="Three panels at one scale, with a bar of 5 metres. (a) One reading: a black point in a pale circle of 5 metres."
            " (b) Ten readings: ten black points in a loose cloud. (c) The point to write: a red cross at the mean of the ten"
            " points, a red circle of 10 metres round it, and a small open square, the true place, inside the circle but not"
            " at its middle.")
def readings(c):
    c.view(0, W, 0, H)
    mean = READ.mean(axis=0)
    assert tuple(mean) == (4.0, 2.0) and np.hypot(*(READ - mean).T).max() < 10
    for k, name in enumerate(["(a)~one reading", "(b)~ten readings", "(c)~the point to write"]):
        o = np.array([0.90 + 1.745 * k, 1.42])
        half = 0.84

        def at(p, o=o):
            return o + PER * (np.asarray(p, float) - mean)
        c.polygon([o + (-half, -half), o + (half, -half), o + (half, half), o + (-half, half)], fill="white", color="muted", width=0.8)
        if k == 0:
            c.circle(at(READ[0]), 5 * PER, color=tint(SKY, 0.2), width=0.9, fill=tint(SKY, 0.8), n=80)
            c.point(at(READ[0]), r=2.0)
            c.segment(o + (-0.74, -0.70), o + (-0.74 + 5 * PER, -0.70), color="ink", width=1.6)
            c.text(o + (-0.74 + 5 * PER + 0.05, -0.70), r"\strut 5~m", pos="right")
        else:
            if k == 2:
                c.circle(at(mean), 10 * PER, color="accent", width=1.3, fill=tint("accent", 0.92), n=100)
            for p in READ:
                c.point(at(p), r=1.7, color="ink" if k == 1 else tint("ink", 0.5))
        if k == 2:
            for q in (1, -1):
                c.segment(at(mean) + (-0.07, -0.07 * q), at(mean) + (0.07, 0.07 * q), color="accent", width=2.0)
            a = 0.045
            x, y = at((0, 0))
            c.polygon([(x - a, y - a), (x + a, y - a), (x + a, y + a), (x - a, y + a)], fill="white", color="ink", width=1.2)
        c.text((o[0], 0.36), r"\strut " + name)
