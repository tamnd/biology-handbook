"""A2, Chapter 2, fig:a2-02-way-back. Left: x = x0 exp(-t ln 2) with a step at each half-time. Right: the made-up counts of the lab, with the curve
that goes through the first two."""

import math

from _a2_02 import CODE, SHADE, Plot, say, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two graphs. Left: distance from rest against time after the load ends, one curve that falls from 100 percent to 50, 25 and 12.5 percent at 1, 2 and 3 half-times, with steps drawn under it. Right: extra heart"
       " beats per minute at 0 to 5 minutes after the stairs, made-up counts 48, 29, 19, 13, 10 and 8 as points, with the curve from the first two points. The curve passes below the last three points.")
COUNTS = (48, 29, 19, 13, 10, 8)
RATE = math.log(48 / 29)
BOX = (0.42, 2.42, 0.48, 2.0)


@figure("a2-02-way-back", size=(w(1), 2.75), panels=2, cols=2, alt=ALT)
def back(a, b):
    assert abs(RATE - 0.504) < 0.0005
    a.view(0, 2.62, 0, 2.42)
    p = Plot(a, BOX, (0, 4), (0, 100))
    for i in range(1, 4):
        h = 100 / 2 ** i
        a.polygon([p.at(i - 1, 0), p.at(i, 0), p.at(i, h), p.at(i - 1, h)], fill=SHADE, color="ink", width=0.6)
    p.frame((0, 1, 2, 3, 4), (0, 50, 100), "half-times", r"\% of the distance")
    p.draw(lambda t: 100 * 2 ** -t, 0, 4)
    for i, words in ((1, r"50 \%"), (2, r"25 \%"), (3, r"12.5 \%")):
        q = p.at(i, 100 / 2 ** i)
        a.point(q, r=2.4)
        say(a, q[0] + 0.05, q[1] + 0.12, words, pos="right", gap=0)
    a.caption = "equal shares"
    b.view(0, 2.62, 0, 2.42)
    p = Plot(b, BOX, (0, 5.4), (0, 50))
    p.frame((0, 1, 2, 3, 4, 5), (0, 10, 20, 30, 40, 50), "minutes after the stairs", "extra beats a minute")
    p.draw(lambda t: 48 * math.exp(-RATE * t), 0, 5.4, color="ink", width=1.1)
    for t, n in enumerate(COUNTS):
        b.circle(p.at(t, n), 0.04, fill="accent", color="accent", width=0.8)
    say(b, *p.at(2.6, 24), "counts", pos="right", gap=0)
    q = p.at(3.1, 21.8)
    b.path([q, p.at(3.03, 15.4)], width=0.6)
    b.caption = "a made-up example"
