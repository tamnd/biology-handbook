"""F2, Chapter 12, fig:half-life-curve. A first-order decay crossing a half, a quarter, an eighth at equal steps."""

from _f2_12 import CODE, frame, w
from _f2_kit import lines
from bhb.figlib import figure

HALF, HIGH = 0.98, 1.9            # inches for a half-life, and for the amount at the start


@figure("f2-12-half-life-curve", size=(w(0.85), 2.9),
        alt="A falling curve of concentration against time for a first-order reaction. The vertical axis is marked"
            " with the fractions one, one half, one quarter and one eighth of the starting concentration. Dotted"
            " lines drop from the curve to the time axis at these fractions. The gaps along the time axis between them"
            " are all equal, each marked one half-life. The curve never quite reaches zero. A note says every"
            " half-life cuts what remains in half.")
def half_life_curve(c):
    frame(c, 3.9, 2.25, None, "fraction left")
    c.text((3.9, 0), "time", pos="right")
    for i, words in enumerate(("1", "1/2", "1/4", "1/8")):
        x, y = i * HALF, HIGH * 0.5 ** i
        c.label((-0.05, y if i < 3 else y - 0.03), words, pos="left")
        if i:
            c.path([(0, y), (x, y), (x, 0)], color="muted", width=0.8, dash="dotted")
            c.arrow((x - HALF + 0.02, -0.12), (x - 0.02, -0.12), color="accent", width=0.9, both=True)
            lines(c, (x - HALF / 2, -0.17), r"one\\half-life", pos="below", color="accent")
    c.curve([(0.05 * i * HALF, HIGH * 0.5 ** (0.05 * i)) for i in range(74)])
    for i in range(4):
        c.point((i * HALF, HIGH * 0.5 ** i), color="ink", r=2.2)
    lines(c, (1.35, 1.6), r"every half-life cuts\\what remains in half", pos="right", align="left")
