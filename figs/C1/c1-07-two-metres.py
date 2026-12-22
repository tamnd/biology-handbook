"""C1, Chapter 7, fig:two-metres (03-two-metres-in-a-tiny-box.md). The DNA of one human cell is about two metres long,
folded into a nucleus about six micrometres across. Blown up by a hundred thousand, that is the same ratio as two
hundred kilometres of fine thread coiled inside a beach ball (ex:thread-in-a-ball). A schematic of our own, not to
scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, SKIN

CODE = "C1"


def person(c, x, foot, top):
    """A plain standing figure between the feet at y=foot and the top of the head at y=top."""
    h = top - foot
    head = top - 0.09 * h
    c.circle((x, head), 0.075 * h, fill=tint(SKIN, 0.4), color=SKIN, width=1.0)
    shoulder = head - 0.1 * h
    hip = foot + 0.42 * h
    c.segment((x, shoulder), (x, hip), color=SKIN, width=2.4)              # trunk
    c.segment((x, shoulder), (x - 0.16 * h, hip + 0.06 * h), color=SKIN, width=1.8)
    c.segment((x, shoulder), (x + 0.16 * h, hip + 0.06 * h), color=SKIN, width=1.8)
    c.segment((x, hip), (x - 0.11 * h, foot), color=SKIN, width=1.8)
    c.segment((x, hip), (x + 0.11 * h, foot), color=SKIN, width=1.8)


@figure("c1-07-two-metres", size=(4.5, 2.6), panels=2,
        alt="Two panels at the same ratio. Left, a person beside a two metre measure, with a tiny dot marked the "
            "nucleus, six micrometres. Right, the ratio blown up a hundred thousand times: a beach ball about sixty "
            "centimetres across beside a fine thread two hundred kilometres long, coiled over a faint map scale.")
def two_metres(a, b):
    # Left: a person for two metres of DNA, folded into a six-micrometre nucleus.
    person(a, -1.3, -3.0, 2.3)
    a.segment((0.4, -3.0), (0.4, 2.3), color="ink", width=1.0)
    for y in (-3.0, 2.3):
        a.segment((0.25, y), (0.55, y), color="ink", width=1.0)
    a.text((0.6, 1.4), "2 m", pos="right")
    a.text((0.0, -3.7), "the DNA of one cell", pos="below", size="footnotesize")
    a.circle((-1.3, -0.4), 0.1, fill=tint(DNA, 0.4), color=DNA, width=1.0)
    a.arrow((-2.6, 0.6), (-1.42, -0.32), color="muted", width=0.8)
    a.text((-2.7, 0.8), "the nucleus, 6 µm", pos="above", color="muted", size="footnotesize")

    # Right: the same ratio blown up a hundred thousand times.
    b.label((0, 3.0), r"\times 10^{5}", pos="above", color="muted")
    for x0 in np.linspace(-2.6, 2.6, 9):         # a faint map scale behind the coil
        b.segment((x0, -2.6), (x0, -2.3), color="muted", width=0.5)
    b.segment((-2.6, -2.45), (2.6, -2.45), color="muted", width=0.5)
    ball = (-1.4, 0.3)
    b.circle(ball, 1.05, fill=tint(SKIN, 0.75), color=SKIN, width=1.2)
    for dx in (-0.5, 0.0, 0.5):                  # beach-ball seams
        b.spline([(ball[0] + dx, ball[1] + 1.0), (ball[0] + dx * 1.7, ball[1]),
                  (ball[0] + dx, ball[1] - 1.0)], color=SKIN, width=0.7)
    b.text((ball[0], ball[1] - 1.5), "a beach ball, 0.6 m", pos="below", size="footnotesize")
    th = np.linspace(0, 10.5 * np.pi, 400)       # a long fine thread coiled up
    rr = 0.1 + 0.052 * th
    b.polyline(np.stack([1.2 + rr * np.cos(th), 0.4 + rr * np.sin(th)], axis=1), color=DNA, width=0.7)
    b.text((1.2, -1.6), "200 km", pos="below")
