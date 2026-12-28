"""C1, Chapter 7, fig:two-metres (03-two-metres-in-a-tiny-box.md). The DNA of one human cell is about two metres long,
folded into a nucleus about six micrometres across. Blown up by a hundred thousand, that is the same ratio as two
hundred kilometres of fine thread coiled inside a beach ball (ex:thread-in-a-ball). A schematic of our own, not to
scale."""

import numpy as np

from _c1_kit import Part, inches, lines
from bhb.figlib import bio, figure, tint
from bhb.figlib.bio import shape
from _c1_07 import DNA, SKIN


CODE = "C1"


@figure("c1-07-two-metres", size=(4.77, 2.6), alt="Left: a human figure beside a two-metre line marked the DNA of one cell. A tiny dot beside them is"
            " marked its nucleus, six micrometres. Right: the same ratio scaled up, a ball about 0.6 metres across"
            " next to a long coil of fine thread marked 200 kilometres.")
def two_metres(c):
    inches(c, 4.77, 2.6)
    # Left: a person of 1.7 m and a line of 2 m at the same scale, and the nucleus as a dot.
    m, y = 0.86, 0.42
    bio.person(Part(c, (0.78, y), 1), long=1.7 * m, level=1)
    c.segment((1.42, y), (1.42, y + 2 * m), color=DNA, width=1.4)
    for h in (0, 2 * m):
        c.segment((1.37, y + h), (1.47, y + h), color=DNA, width=1.0)
    c.text((1.48, y + 1.5 * m), "2 m", pos="right")
    c.text((0.95, 0.14), "the DNA of one cell", pos="center")
    c.circle((1.72, y + 0.55 * m), 0.012, fill=SKIN, color=SKIN, width=0.6)
    lines(c, (1.98, y + 0.26 * m), r"its nucleus:\\6 µm")
    c.segment((1.72, y + 0.52 * m), (1.86, y + 0.42 * m), color="muted", width=0.5)
    # Right: both a hundred thousand times larger.
    c.segment((2.52, 0.05), (2.52, 2.45), color="light", width=0.8)
    c.label((3.6, 2.32), r"\times 10^{5}", pos="center", color="muted")
    ball = (3.1, 0.86)
    c.circle(ball, 0.3, fill=tint(SKIN, 0.8), color=SKIN, width=1.2)
    for dx in (-0.5, 0.0, 0.5):
        c.spline([(ball[0], ball[1] + 0.3), (ball[0] + dx * 0.36, ball[1]), (ball[0], ball[1] - 0.3)], color=SKIN, width=0.7)
    lines(c, (3.1, 0.24), r"a beach ball,\\0.6 m")
    pts = shape.thread(shape.place(shape.blob(0.55, 0.68, rough=0.03), (4.03, 1.36)), np.random.RandomState(4), 26, 0.04)
    c.polyline(pts, color=DNA, width=0.6)
    c.text((4.1, 0.5), "200 km of thread", pos="center", color=DNA)
