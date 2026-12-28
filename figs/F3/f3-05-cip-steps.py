"""F3, Chapter 5, fig:f3-05-cip-steps. With the lowest group at the back, one to two to three runs clockwise in R and
anticlockwise in S."""

import math

import numpy as np

from _f3_kit import CODE, Mol, Part, ball, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-cip-steps", size=(5.02, 2.3),
        alt="Two tetrahedral carbons side by side. On each the group ranked four, the lowest priority, points"
            " back on a hashed wedge, and groups one, two and three sit in front in small circles. On the left a"
            " red curved arrow runs from one to two to three clockwise, labelled R. On the right the same arrow"
            " runs anticlockwise, labelled S.")
def cip_steps(c):
    inch(c)
    for x, s, words in ((1.1, 1, "clockwise: R"), (3.8, -1, "anticlockwise: S")):
        p = Part(c, (x, 0))
        Mol(p, (0, 0), "C 0,0; Z:Y C 150 /", b=0.42, width=1.3, flip=s < 0, bare=True)
        for text, a in (("1", 90), ("2", -30), ("3", 210)):
            t = np.array([s * math.cos(math.radians(a)), math.sin(math.radians(a))])
            p.segment((0, 0), 0.4 * t, width=1.3)
            ball(p, 0.5 * t, 0.115, text, fill="accent", k=0.8)
        t = np.array([-s * math.cos(math.radians(30)), 0.5])
        ball(p, 0.54 * t, 0.115, "4", fill="light", k=0.4)
        angles = [math.radians(90 - s * a) for a in np.linspace(17, 222, 16)]
        p.spline([(0.72 * math.cos(a), 0.72 * math.sin(a)) for a in angles], arrow="->", color="accent", width=1.4)
        c.text((x, -0.92), words, pos="center", color="accent")
