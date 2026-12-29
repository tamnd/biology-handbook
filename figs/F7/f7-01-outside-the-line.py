"""F7, Chapter 1, fig:f7-01-outside-the-line. A line is tested only between its known samples.

The made-up true signal follows the line up to 80 ng. Above it the signal fills up: it comes closer to a ceiling 175
units higher, and starts with the slope of the line."""

import math

from _f7_01 import CODE, CUT, KNOWN, PALE, SLOPE, frame, inch, lines, say  # noqa: F401
from bhb.figlib import BACK, figure

HIGH, WIDE, ROOM = 2.55, 4.75, 175.0


def line(x):
    return CUT + SLOPE * x


def true(x):
    if x <= 80:
        return line(x)
    return line(80) + ROOM * (1 - math.exp(-SLOPE * (x - 80) / ROOM))


@figure(
    "f7-01-outside-the-line",
    size=(5.33, 3.35),
    alt=(
        "Band units against nanograms of protein X. A shaded field from 10 to 80 nanograms holds the known samples on a "
        "straight line, which goes on beyond it as a dashed line to 1,000 units. The true signal bends away below: about 520 at "
        "120 nanograms, 560 at 160 and 575 at 200. A band of 560 is read as 111 nanograms from the dashed line, and in "
        "truth 160 are there."
    ))
def outside(c):
    inch(c)
    at = frame(c, 0, 0, WIDE, HIGH, (0, 210), (0, 1050), (0, 40, 80, 120, 160, 200), (0, 200, 400, 600, 800))
    p, q = at(10, 0), at(80, 1050)
    c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=PALE, color=None, width=0, layer=BACK)
    c.segment(at(0, line(0)), at(80, line(80)), width=1.2)
    c.segment(at(80, line(80)), at(199.5, line(199.5)), width=1.1, dash="dashed")
    c.curve([at(80 + k, true(80 + k)) for k in range(0, 126, 2)], color="series1", width=1.8)
    for u, v in KNOWN:
        c.point(at(u, v), r=2.6)
    x = (560 - CUT) / SLOPE
    c.segment(at(0, 560), at(160, 560), color="muted", width=0.9)
    c.arrow(at(x, 560), at(x, 8), color="muted", width=1.0)
    c.arrow(at(160, 560), at(160, 8), color="series1", width=1.0)
    c.point(at(160, 560), color="series1", r=2.8)
    c.point(at(x, 560), hollow=True, r=2.8)
    lines(c, (at(45, 0)[0], at(0, 930)[1]), "the line has|been tested here", gap=0)
    lines(c, (at(x, 0)[0] - 0.06, at(0, 180)[1]), "read:|111 ng", pos="left", align="right", gap=0)
    lines(c, (at(160, 0)[0] + 0.06, at(0, 180)[1]), "true:|160 ng", pos="right", align="left", color="series1", gap=0)
    lines(c, (at(157, 0)[0], at(0, 870)[1]), "what the|line says", pos="left", align="right", gap=0)
    lines(c, (at(180, 0)[0], at(0, 680)[1]), "what the band does", color="series1", gap=0)
    say(c, WIDE / 2, -0.34, "protein X (ng)")
    say(c, -0.4, HIGH + 0.15, "band", pos="right", gap=0)
